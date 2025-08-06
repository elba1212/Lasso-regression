import os
import pandas as pd

def load_datasets(paths, data, differ, contrast_table, ROI_size):
    """
    Loads the main tables needed for the LASSO regression analysis.
    Arguments:
        paths: dict from get_paths()
        data: str, e.g. 'G', 'OG', 'UG', 'full_triangle'
        differ: str, e.g. 'diff2_pos', etc.
        contrast_table: str, e.g. 'posneutReward'
        ROI_size: str, e.g. 'Sphere3', 'Voxels', etc.
    Returns:
        table_diff_th1: pd.DataFrame
        activity_table: pd.DataFrame
        reduced_other_parameters: pd.DataFrame
        (and other tables as needed)
    """
    dataPath = paths['dataPath']
    MRIanalyisisPath = paths.get('MRIanalyisisPath', None)

    # --- Load discrimination difference table ---
    # Try to mimic the MATLAB logic for file selection
    if 'diff' in differ:
        diff_file = f"{data}_data_differences_3vertex_threshold1_MRI.csv"
    else:
        diff_file = f"{data}_data_mask_line_3vertex_threshold1_MRI.csv"
    
    file_path = os.path.join(dataPath, diff_file)
    print(f"Attempting to load: {file_path}")
    
    try:
        table_diff_th1 = pd.read_csv(file_path)
        print(f"Successfully loaded CSV file. Shape: {table_diff_th1.shape}")
        print(f"Columns: {table_diff_th1.columns.tolist()}")
    except Exception as e:
        print(f"Error loading CSV file: {e}")
        raise

    # Add new variables (differences between columns)
    if set(['diff1_pos', 'diff1_neg', 'diff2_pos', 'diff2_neg']).issubset(table_diff_th1.columns):
        table_diff_th1['diff1pos_minus_diff1neg'] = table_diff_th1['diff1_pos'] - table_diff_th1['diff1_neg']
        table_diff_th1['diff2pos_minus_diff2neg'] = table_diff_th1['diff2_pos'] - table_diff_th1['diff2_neg']
        table_diff_th1['diff_recovery_pos_neg'] = table_diff_th1['diff2pos_minus_diff2neg'] - table_diff_th1['diff1pos_minus_diff1neg']
        table_diff_th1['diff1neg_minus_diff1pos'] = -table_diff_th1['diff1pos_minus_diff1neg']
        table_diff_th1['diff2neg_minus_diff2pos'] = -table_diff_th1['diff2pos_minus_diff2neg']
        table_diff_th1['diff_recovery_neg_pos'] = table_diff_th1['diff2neg_minus_diff2pos'] - table_diff_th1['diff1neg_minus_diff1pos']

    # --- Load brain activity table ---
    if MRIanalyisisPath is not None:
        activity_file = os.path.join(MRIanalyisisPath, 'DecisionStim', 'both_subjectActivityALL_DecisionStim.xlsx')
        if os.path.exists(activity_file):
            print(f"Loading brain activity from: {activity_file}")
            
            # Read the Excel file
            activity_xls = pd.ExcelFile(activity_file)
            table_brain_activity = activity_xls.parse(activity_xls.sheet_names[0])
            
            # Get column names (equivalent to namesCell_brainActivity)
            namesCell_brainActivity = table_brain_activity.columns[2:].tolist()  # Skip first 2 columns
            
            # Divide into contrast tables (equivalent to MATLAB logic)
            posnegReward_cols = [i+2 for i, col in enumerate(namesCell_brainActivity) if 'posnegReward' in col]
            negneutReward_cols = [i+2 for i, col in enumerate(namesCell_brainActivity) if 'negneutReward' in col]
            posneutReward_cols = [i+2 for i, col in enumerate(namesCell_brainActivity) if 'posneutReward' in col]
            posnegFace_cols = [i+2 for i, col in enumerate(namesCell_brainActivity) if 'posnegFace' in col]
            negneutFace_cols = [i+2 for i, col in enumerate(namesCell_brainActivity) if 'negneutFace' in col]
            posneutFace_cols = [i+2 for i, col in enumerate(namesCell_brainActivity) if 'posneutFace' in col]
            
            # Select contrast table based on contrast_table parameter
            if contrast_table == 'posnegReward':
                contrast_cols = posnegReward_cols
            elif contrast_table == 'negneutReward':
                contrast_cols = negneutReward_cols
            elif contrast_table == 'posneutReward':
                contrast_cols = posneutReward_cols
            elif contrast_table == 'posnegFace':
                contrast_cols = posnegFace_cols
            elif contrast_table == 'negneutFace':
                contrast_cols = negneutFace_cols
            elif contrast_table == 'posneutFace':
                contrast_cols = posneutFace_cols
            else:
                print(f"Warning: Unknown contrast_table '{contrast_table}', using all columns")
                contrast_cols = list(range(2, len(table_brain_activity.columns)))
            
            # Select ROI columns based on ROI_size
            if ROI_size == 'Voxels':
                activity_col = list(range(0, 133, 7))  # 1:7:133
            elif ROI_size == 'Sphere3':
                activity_col = list(range(1, 133, 7))  # 2:7:133
            elif ROI_size == 'Sphere5':
                activity_col = list(range(2, 133, 7))  # 3:7:133
            elif ROI_size == 'Sphere8':
                activity_col = list(range(3, 133, 7))  # 4:7:133
            elif ROI_size == 'Sphere10':
                activity_col = list(range(4, 133, 7))  # 5:7:133
            elif ROI_size == 'ROI':
                activity_col = list(range(5, 133, 7))  # 6:7:133
            elif ROI_size == 'ROIActive':
                activity_col = list(range(6, 133, 7))  # 7:7:133
            else:
                print(f"Warning: Unknown ROI_size '{ROI_size}', using all columns")
                activity_col = list(range(len(contrast_cols)))
            
            # Select the appropriate columns
            selected_cols = [contrast_cols[i] for i in activity_col if i < len(contrast_cols)]
            activity_table = table_brain_activity.iloc[:, selected_cols]
            
            # Remove missing values (equivalent to rmmissing)
            activity_table = activity_table.dropna(axis=1)
            
            # Extract variable names (equivalent to extractBetween logic)
            new_varnames = []
            for col in activity_table.columns:
                parts = col.split('_')
                if len(parts) >= 2:
                    # Extract the part between first and second underscore
                    new_name = parts[1] if len(parts) > 1 else col
                else:
                    new_name = col
                new_varnames.append(new_name)
            
            activity_table.columns = new_varnames
            print(f"Activity table shape after processing: {activity_table.shape}")
            print(f"Activity table columns: {activity_table.columns.tolist()}")
            
        else:
            print(f"Warning: Activity file not found: {activity_file}")
            activity_table = None
    else:
        print("Warning: MRIanalyisisPath not available")
        activity_table = None

    # --- Load other parameters ---
    other_parameters_file = os.path.join(dataPath, 'allParameters.xlsx')
    if os.path.exists(other_parameters_file):
        other_parameters = pd.read_excel(other_parameters_file)
        # Remove undesired variables (by index, as in MATLAB)
        undesired_variables = list(range(0, 4)) + list(range(39, 84)) + [94] + list(range(101, 104)) + list(range(224, 264))
        reduced_other_parameters = other_parameters.drop(other_parameters.columns[undesired_variables], axis=1)
    else:
        reduced_other_parameters = None

    # Return DataFrames directly
    return table_diff_th1, activity_table, reduced_other_parameters