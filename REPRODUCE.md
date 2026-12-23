# Reproduce or explore the project

## Excel

Download `excel/Retail_Executive_Dashboard.xlsx`, open in Microsoft Excel Desktop, enable editing if required and set Formulas > Calculation Options > Automatic. Select a year and channel in Executive. Scenario input cells B5:B7 accept percentages; use values strictly above -100%. Invalid input validation is not implemented. The workbook contains aggregate data, so no CSV download is required for interactive use.

## Power BI Desktop (Windows)

1. Download and extract the entire repository. Obtain the original six CSV files from the [Maven dataset page](https://mavenanalytics.io/data-playground/global-electronics-retailer). Keep these in a separate local folder, not in Git.
2. Install Python 3 if needed for the optional automated preparation route. In File Explorer open `implementation/phase8`, type `cmd` in the address bar, and run (replace the example path):

   ```bat
   py prepare_powerbi_data.py "C:\path\to\raw_csv_folder"
   py configure_path.py
   ```

   The first script produces the 11 expected CSVs in `implementation/phase8/data` (ignored by Git). It uses Python's standard library and does not regenerate or overwrite the report. The second sets the local Power BI DataFolder parameter. If you already have the 11 matching processed CSVs from the private working copy, you can simply copy them into this local data folder and skip the first script.
3. Without Python, prepare the tables manually using the historical [data preparation](implementation/phase2/documentation/Replication_Guide.md), [RFM and cohort](implementation/phase5/documentation/Replication_Guide.md), [monthly history](implementation/phase6/documentation/Replication_Guide.md) and [Power BI](implementation/phase8/documentation/Replication_Guide.md) guides. For configuration only, open `implementation/phase8/power-bi/Retail.SemanticModel/model.bim` in Notepad and replace `C:\\REPLACE_ME\\data` with the full absolute path to your local prepared data folder, doubling each backslash in the JSON text. Save.
4. Open `implementation/phase8/power-bi/Retail.pbip` in current Power BI Desktop. Select Home > Refresh, then Apply changes if prompted. Enable PBIP/PBIR support if required by your version. Save locally, never commit your configured path or generated `.pbi` cache.
5. Compare the full-history cards with README. For 2019 Online, expected revenue $3.91m, gross profit $2.29m, orders 2,006 and customers 1,841. Reset filters after testing. Review the five report pages and the scenario at 0% for all inputs.

The prepared CSVs are not included because individual-level records are intentionally kept private. The data-only preparation script has been checked against the supplied source extract. Native Desktop acceptance applies to the owner’s tested local copy, not a fresh installation of the public copy. Historic build scripts are retained for methodology and may depend on `artifact_tool` or missing private inputs. Do not run the historical Power BI generator over the final project.
