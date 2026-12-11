"""Date handling on the C3 collision path (issue #879).

``collision.parse_event_date`` delegates to ``parse_iso_date_lenient``. Before
that change it read a timestamped value such as ``2024-03-20T00:00:00`` as
missing. That caused a missed join, and also a false join, because C3 joins any
same-company hit onto a dateless row.
"""

from __future__ import annotations

from typing import Any

import pytest

from sbir_etl.enrichers.ma_discovery import collision
from sbir_etl.enrichers.ma_discovery.collision import apply_c3


pytestmark = pytest.mark.fast


def _existing(event_date: str) -> list[dict[str, Any]]:
    return [
        {
            "company_name": "Aether Photonics, Inc.",
            "acquirer": "Helios Defense",
            "event_date": event_date,
            "confidence": "low",
            "signals": {"efts_acquisition_text": True},
        }
    ]


def _hit(event_date: str) -> list[dict[str, Any]]:
    return [
        {
            "company_name": "Aether Photonics",
            "acquirer": "Helios Defense",
            "event_date": event_date,
            "confidence": "medium",
        }
    ]


def _assert_joins(result: collision.CollisionResult) -> None:
    assert result.inserted == []
    assert len(result.rows) == 1
    assert result.rows[0]["signals"]["discovery_confirmed"] is True


def _assert_does_not_join(result: collision.CollisionResult) -> None:
    assert len(result.inserted) == 1
    assert len(result.rows) == 2
    assert "discovery_confirmed" not in result.rows[0]["signals"]


def test_timestamped_hit_joins_dated_row() -> None:
    _assert_joins(apply_c3(_existing("2024-03-01"), _hit("2024-03-20T00:00:00")))


def test_timestamped_rows_with_distant_dates_do_not_join() -> None:
    # Before #879 the timestamped row looked dateless, and C3 joins any
    # same-company hit onto a dateless row, so these two events merged.
    _assert_does_not_join(apply_c3(_existing("2024-01-05T00:00:00"), _hit("2024-06-01")))


@pytest.mark.parametrize(
    ("existing", "hit"),
    [
        ("2024-03-01", "2024-03-20T00:00:00"),
        ("2024-03-01T09:15:00", "2024-03-20"),
        ("2024-03-01 09:15:00", "2024-03-20T23:59:00Z"),
        ("2024-03-01T22:00-05:00", "2024-03-31"),
    ],
)
def test_timestamped_rows_within_window_join(existing: str, hit: str) -> None:
    _assert_joins(apply_c3(_existing(existing), _hit(hit)))


@pytest.mark.parametrize(
    ("existing", "hit"),
    [
        ("2024-01-05T00:00:00", "2024-06-01"),
        ("2024-01-05", "2024-06-01T00:00:00"),
        # Local date as written: 2024-03-01T22:00-05:00 is March 1, so it is 31
        # days from April 1 and outside the 30-day window. A UTC conversion would
        # make it March 2 and wrongly bring it inside.
        ("2024-03-01T22:00-05:00", "2024-04-01"),
    ],
)
def test_dates_outside_window_stay_apart(existing: str, hit: str) -> None:
    _assert_does_not_join(apply_c3(_existing(existing), _hit(hit)))


@pytest.mark.parametrize("value", ["", "   ", None, "2024-01-05abc", "20240105", "2024-W01-5"])
def test_unparseable_dates_read_as_missing(value: object) -> None:
    assert collision.parse_event_date(value) is None


@pytest.mark.parametrize("existing", ["20240105", "2024-W01-5"])
def test_rejected_date_shapes_read_as_dateless_rows(existing: str) -> None:
    # Known risk, recorded on purpose. These shapes now read as missing, and
    # C3's dateless rule joins any same-company hit onto a dateless row, so a
    # hit from a distant date merges here. No current producer writes these
    # shapes: extractor._parse_iso_date emits only YYYY-MM-DD.
    _assert_joins(apply_c3(_existing(existing), _hit("2030-12-31")))
