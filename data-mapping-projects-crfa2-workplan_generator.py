#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CRFA 2.0 Data Mapping Work Plan Generator
Auteur: M. Kella DOUZOUNÉ
"""

from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Border, Side, Alignment
from openpyxl.utils import get_column_letter
import zipfile
import shutil

# COLORS
COLORS = {
    'header_dark': "333333",
    'accent_blue': "0066CC",
    'phase_1': "4A90D9",
    'phase_2': "5B9BD5",
    'phase_3': "70AD47",
    'phase_4': "FFC000",
    'phase_5': "C55A11",
}

# ... (copiez tout votre code ici) ...

def main():
    wb = Workbook()
    # ... vos fonctions ...
    output_path = "Plan_Travail_CRFA2_DataMapping_Bilingual.xlsx"
    wb.save(output_path)
    print(f"✅ Plan généré: {output_path}")

if __name__ == "__main__":
    main()
