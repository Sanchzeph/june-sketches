# Simple Guide: Updating June's Master Drug List

This is the easiest safe workflow.

## What you edit

Only edit:

- `June_Master_Drug_List_Cleaned.xlsx`

Do **not** edit the HTML file to update drug suggestions.

## What happens next

After updating the Excel file, run:

- `refresh_master_drug_assets.cmd`

That rebuilds:

- `master_drug_suggestions.json`
- `master_drug_suggestions.js`

The HTML reads `master_drug_suggestions.js`.

## What to keep together

These files should stay in the same folder:

- `june-debug-fixed-v44.html`
- `master_drug_suggestions.js`

If they are separated, the suggestions will fall back to the small built-in backup list.

## Is this completely safe?

It is **safe enough for a controlled local workflow**, but not something to trust blindly.

Why:

1. The generated suggestion list only suggests matches.
2. Brand names can still be ambiguous.
3. Some inventory files still mix categories with true generics.

So the safe rule is:

- use suggestions to speed work up
- still review important new mappings before treating them as final truth

## Best practice

1. Keep a backup copy of the Excel file.
2. Make updates in Excel.
3. Run the refresh file.
4. Test one or two new-drug suggestions in the HTML.
5. If the suggestions look wrong, fix the Excel source and refresh again.

## When you send more inventory files

We can run them through the processor and use the confirmed results to improve:

- the master list
- the alias library
- the generic matching quality over time
