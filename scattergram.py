import time

import numpy as np
import pandas as pd
import math
from decimal import Decimal, ROUND_HALF_UP

# initialize 14x15
arr = np.full((14, 15), 0, dtype=object)

def arrays(row_list=None, col_list=None, data_list=None):
    global arr
    arr[:] = 0 

    if row_list is not None:
        for r, c, d in zip(row_list, col_list, data_list):
            arr[r][c] = d
    
    for r in range(1, 9): 
        arr[r, 10] = np.sum(arr[r, 1:10].astype(int)) 
    for c in range(1, 10): 
        arr[9, c] = np.sum(arr[1:9, c].astype(int))

    fy_sum = np.sum(arr[1:9, 10].astype(int))  
    fx_sum = np.sum(arr[9, 1:10].astype(int))

    if fy_sum == fx_sum and fx_sum != 0:
        global fy_fx_total
        arr[9, 10] = fx_sum
        fy_fx_total = arr[9, 10] 
        
        fx_vals = arr[9, 1:10].astype(int)
        x_max_idx = np.argmax(fx_vals) + 1 
        dx_vector = [0] + [c - x_max_idx for c in range(1, 10)]

        fy_vals = arr[1:9, 10].astype(int)
        y_max_idx = np.argmax(fy_vals) + 1 
        dy_vector = [0] + [y_max_idx - r for r in range(1, 9)]

        for c in range(1, 10):
            d_x = dx_vector[c]
            arr[10, c] = ('0' + "\u2093") if d_x == 0 else d_x
            fxdx = int(arr[9, c]) * d_x
            arr[11, c] = fxdx
            arr[12, c] = d_x * fxdx
        
        for r in range(1, 9):
            d_y = dy_vector[r]
            arr[r, 11] = ('0' + "\u1D67") if d_y == 0 else d_y
            fydy = int(arr[r, 10]) * d_y
            arr[r, 12] = fydy
            arr[r, 13] = d_y * fydy

        for r in range(1, 9):
            row_sum_dxdy = 0
            for c in range(1, 10):
                val = int(arr[r, c])
                if val != 0:
                    cell_dxdy = val * dx_vector[c] * dy_vector[r]
                    row_sum_dxdy += cell_dxdy
                    arr[13, c] += cell_dxdy
            arr[r, 14] = row_sum_dxdy
            
    else:
        arr[9, 10] = "ERR"

    # --- the slicing fix---
    col_names = ['35-39', '40-44', '45-49', '50-54', '55-59', '60-64', '65-69', '70-74', '75-79', 'f\u1D67', 'd\u1D67', 'f\u1D67d\u1D67', 'f\u1D67d²\u1D67', 'd\u2093d\u1D67']
    row_names = ['90-99', '80-89', '70-79', '60-69', '50-59', '40-49', '30-39', '20-29', 'f\u2093', 'd\u2093', 'f\u2093d\u2093', 'f\u2093d²\u2093', 'd\u2093d\u1D67']

    # slice the array from index 1 to the end for both dimensions
    clean_arr = arr[1:, 1:]
    
    df = pd.DataFrame(clean_arr, columns=col_names, index=row_names)
    print("\n", df)

info_data = {
    "row":    [8, 7, 6, 6, 6, 5, 5, 5, 4, 4, 4, 3, 3, 2, 2, 2, 1],
    "column": [1, 2, 2, 3, 5, 4, 5, 6, 4, 5, 8, 7, 8, 6, 8, 9, 9],
    "data":   [2, 3, 1, 5, 1, 5, 2, 3, 2, 9, 1, 5, 1, 2, 1, 1, 1]
}

arrays(info_data["row"], info_data["column"], info_data["data"])

#both dxdy sum only one to use
y_dxdy_sum = np.sum(arr[1:9, 14].astype(int))
x_dxdy_sum = np.sum(arr[13, :10].astype(int))

if y_dxdy_sum != x_dxdy_sum:
    print("d\u2093d\u1D67 x & y-axis: Does NOT Match!")

#fxdx & fydy sum 
fydy = np.sum(arr[1:9, 12].astype(int))
fxdx = np.sum(arr[11, :10].astype(int))

N = fy_fx_total 

# fxd2x sum
fxd2x = np.sum(arr[12, :10].astype(int))

# fyd2y sum
fyd2y = np.sum(arr[1:9, 13].astype(int))

# first step: result of dxdy - ((fxdx) * (fydy) / N)
dxdy_fxdx_fydy_N = x_dxdy_sum - ((fxdx) * (fydy) / N)

# second step: result of (fxd2x - ((fxdx**2) / N)) * (fyd2y - ((fydy**2) / N))
fxd2x_fyd2y_fxdx_fydy_N = (fxd2x - ((fxdx**2) / N)) * (fyd2y - ((fydy**2) / N))

# third step: find the square root of fxd2x_fyd2y_fxdx_fydy_N Variable
fxd2x_fyd2y_fxdx_fydy_N_sqrt = math.sqrt(fxd2x_fyd2y_fxdx_fydy_N)

# FINAL STEP: dxdy_fxdx_fydy_N / fxd2x_fyd2y_fxdx_fydy_N_sqrt

final_answer = Decimal(dxdy_fxdx_fydy_N / fxd2x_fyd2y_fxdx_fydy_N_sqrt).quantize(Decimal("0.00"), rounding=ROUND_HALF_UP)

print()
for _ in range(3):
    for dots in [".  ", ".. ", "..."]:
        print(f"\rCalculating Data{dots}", end='', flush=True)
        time.sleep(0.4)
        
print("\rData calculated... Done!")

# \033[32m starts green; \033[0m resets back to normal
print(f'\n\033[32m{final_answer}\033[0m is the answer \n')





