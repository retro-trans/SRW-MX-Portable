"""Build the PS2 v0.9.15 Objectives footer test ISO."""
from build_ps2_ui_report_0913 import build
from fix_ps2_objective_stage_label import patch
from verify_ps2_objective_stage_label import verify


if __name__ == '__main__':
    build('0.9.15', '0.9.14', patch, verify)
