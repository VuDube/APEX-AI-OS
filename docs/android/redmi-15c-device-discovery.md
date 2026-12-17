# Redmi 15C — Device Discovery Gate

**Status:** `blocked` — physical device not yet connected for a discovery
session (owner decision, 2026-12-17: defer to device session).
**Applies to:** Xiaomi Redmi 15C, 4 GB RAM (family-level only — exact
variant unknown until recorded below).

## Why this gate exists

ProductBrief §14.1: the product family has market-dependent SoC/radio
variants. No chipset, Android version, page-size or performance claim may
enter a release requirement without reading the actual device. PDF-era
budgets are hypotheses, never targets.

## Discovery session checklist (fill from the device)

Run on the device: Settings → About phone, and (with USB debugging or a file
export) capture the following. Record verbatim values — no rounding.

| # | Field | Where to read | Recorded value |
|---|---|---|---|
| 1 | Model number (e.g. 241FAXXX...) | Settings → About phone → Model number | pending_discovery |
| 2 | Marketing name | Settings → About phone → Device name | pending_discovery |
| 3 | Android version | Settings → About phone → Android version | pending_discovery |
| 4 | Security patch level | Settings → About phone → Android version | pending_discovery |
| 5 | HyperOS version | Settings → About phone → OS version | pending_discovery |
| 6 | Build number | Settings → About phone → Build number | pending_discovery |
| 7 | SoC / hardware | Settings → About phone → Processor (or `getprop ro.board.platform`, `ro.hardware`) | pending_discovery |
| 8 | ABI list | `getprop ro.product.cpu.abilist` | pending_discovery |
| 9 | Total/available RAM | Settings → About phone, or `dumpsys meminfo` total | pending_discovery |
| 10 | Storage total/available | Settings → Storage | pending_discovery |
| 11 | Page size (if measurable) | `getconf PAGESIZE` via adb shell (needs permission) | pending_discovery |
| 12 | Battery capacity | Settings → Battery (or spec label against device) | pending_discovery |

## Host app versions to record at the same session

| App | Recorded version | Source |
|---|---|---|
| Yhoanes Antigravity for Android | pending_discovery | app settings/about |
| Agora | pending_discovery | app settings/about |
| DSH Mobile | pending_discovery | app settings/about |

## Baseline measurements to plan (Phase 7 gate)

Peak PSS/RSS per host/workflow; cold start; memory-pressure kills; CPU/
thermal throttling; battery drain; storage footprint; network transfer;
offline behaviour. Thresholds are **agreed from measured baselines** — an
invented "≤2.5 GB" style assertion is prohibited (ProductBrief §14.3).

## Exit condition

This file's table filled with verbatim values + recorded date/session
evidence → `quality/requirements/register.json` REQ rows unblock; adapters
may then pin `tested_host_version` after install tests.
