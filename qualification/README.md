# Windows x64 preview acceptance tests

Use only in a disposable test account with a clean preview install.
The workflow checks the exact installer and installed files, creates a
portable profile for automated testing and exercises the original Weather
Routing engine with synthetic winds and software rendering. It checks the
final route against chart data, then checks rejection of insufficient depth,
charted land and missing coverage. It also verifies persistence through
uninstall and reinstall.

The small US5OLMCB.000 file is an archived NOAA Puget Sound S-57 test cell.
The two test GRIB files contain synthetic winds for September 2026.
These fixtures are for automated tests only. Do not use them for navigation.
