#!/usr/bin/env python3
from pathlib import Path

def replace_once(path, old, new):
    p = Path(path)
    data = p.read_text()
    count = data.count(old)
    if count != 1:
        raise SystemExit(f"{path}: expected one match, found {count}")
    p.write_text(data.replace(old, new, 1))

replace_once(
    "iDroid/app/src/dev/idroid/panel/MainActivity.java",
    "UpdateCheck.onLaunch(this);  // a newer release on GitHub: offered in a dialog",
    "// iDroid-Next: upstream update checks are disabled."
)

replace_once(
    "iDroid/app/src/dev/idroid/panel/SettingsActivity.java",
    """        updateDetail = row(g, getString(R.string.settings_update), getString(R.string.settings_version, version()), v -> checkUpdate());
        if (checking) updateDetail.setText(R.string.update_checking);
        ui.switchRow(g, getString(R.string.settings_beta), getString(R.string.settings_beta_detail), UpdateCheck.beta(this),
                (button, checked) -> {
                    UpdateCheck.setBeta(this, checked);
                    if (checked) button.post(this::checkUpdate);  // what turning it on is for
                });
        ui.footer(g, getString(R.string.settings_beta_note));
""",
    """        // iDroid-Next: upstream update controls removed.
"""
)

replace_once(
    "iDroid/app/src/dev/idroid/panel/UpdateSite.java",
    'static final String REPO = "tiann/iDroid";',
    'static final String REPO = "paypalinversioncamilo-art/HyperIsland-Hyperos2";'
)

print("iDroid-Next: upstream update prompt and settings controls disabled.")
