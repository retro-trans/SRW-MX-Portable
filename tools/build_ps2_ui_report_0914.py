"""Build the PS2 v0.9.14 Parts and Pilot Training test ISO."""
from build_ps2_ui_report_0913 import build
from fix_ps2_ui_report_0914 import patch
from verify_ps2_ui_report_0914 import verify


if __name__ == '__main__':
    build('0.9.14', '0.9.13', patch, verify)
