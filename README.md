# Huawei Health EU for Home Assistant

[Italiano](README.it.md)

Unofficial Home Assistant integration that reads Huawei Health data (steps, heart rate, sleep, stress, workouts) from the Huawei Health app cloud, **using the European servers only**.

It is a modified version of [and7ey/huawei_health](https://github.com/and7ey/huawei_health) (MIT license).

> **Warning.** This is not an official Huawei API: the integration signs in as the Huawei Health app. It may stop working at any time, and it gives this code access to your health data. It is not a medical device.

## Differences from the original

- Data and token requests go to the European servers only, with no fallback to other regions.
- Italian translation.
- Fixed two missing icons.

The sign-in page is Huawei's general one (`oauth-login.cloud.huawei.com`).

## Installation

1. Open **HACS → ⋮ → Custom repositories**.
2. Add `https://github.com/stefanodr/ha-huawei-health-eu`, type **Integration**.
3. Search for **Huawei Health EU** and download it.
4. Restart Home Assistant.

It uses the same domain (`huawei_health`) as the original, so only one of the two can be installed.

## Configuration (from a PC)

1. **Settings → Devices & services → Add integration → Huawei Health**.
2. Open the link shown and sign in with your HUAWEI ID.
3. Press **F12**, then **Ctrl+Shift+M** (mobile view) and reload.
4. In DevTools open **Network** and tick **Preserve log**, then allow access.
5. Press **Ctrl+F** in the Network panel, search `hms://` and copy the whole `hms://redirect_url?code=...` address (usually in the `Location` header).
6. In Home Assistant press **Submit** and paste it.

The code works once and expires in a few minutes. Never share it. You need to sign in again every 180 days.

## Notes

- Your watch must first sync with the Huawei Health app.
- "SpO2 during sleep" is the night average only; manual measurements are not shown.
- Sleep apnea results are not read.
