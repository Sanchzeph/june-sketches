# Processing More Inventory Files

This is the easiest way to keep adding more pharmacy inventory files into the June drug-matching workflow.

## What you edit

You do **not** edit the HTML.

You only work with:

- `June_Master_Drug_List_Cleaned.xlsx`
- new inventory CSV files

## To refresh the master suggestion list

1. Update `June_Master_Drug_List_Cleaned.xlsx`
2. Double-click:

- `refresh_master_drug_assets.cmd`

That rebuilds:

- `master_drug_suggestions.json`
- `master_drug_suggestions.js`

The HTML file reads `master_drug_suggestions.js`.

## To process more inventory files

Use:

```powershell
python process_more_inventory_files.py "Inventory1.csv" "Inventory2.csv"
```

Each file gets its own output folder inside:

- `more_inventory_outputs`

And each folder contains:

- cleaned candidates
- review queue
- alias suggestions
- unmatched clusters
- workbook output

## Best workflow

1. Add new mappings to the master Excel file
2. Refresh the master drug assets
3. Run new inventory files through the processor
4. Review unmatched and category-like rows
5. Feed confirmed results back into the master Excel file

That gives June a safe learning loop without editing app code every time.
