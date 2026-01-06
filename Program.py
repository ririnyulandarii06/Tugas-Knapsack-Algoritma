def solve_knapsack_dp(capacity, items):
    n = len(items)
    scale = 10 
    capacity_scaled = int(capacity * scale)
    
    weights = [int(item['w'] * scale) for item in items]
    profits = [item['p'] for item in items]
    
    # 1. Membuat Tabel DP
    dp = [[0 for _ in range(capacity_scaled + 1)] for _ in range(n + 1)]
    
    # 2. Mengisi Tabel (Bottom-Up)
    for i in range(1, n + 1):
        w_item = weights[i-1]
        p_item = profits[i-1]
        for w in range(capacity_scaled + 1):
            if w_item <= w:
                dp[i][w] = max(p_item + dp[i-1][w - w_item], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
    
    max_profit = dp[n][capacity_scaled]
    
    # 3. Melacak Item Terpilih
    selected_items = []
    w_curr = capacity_scaled
    for i in range(n, 0, -1):
        if dp[i][w_curr] != dp[i-1][w_curr]:
            item_index = i - 1
            selected_items.append(items[item_index])
            w_curr -= weights[item_index]
            
    return max_profit, selected_items

# --- DATA ---
items_data = [
    {'id': 1, 'name': "Sepatu Onitsuka",   'w': 1.0, 'p': 150},
    {'id': 2, 'name': "Tas Gentlewoman",   'w': 0.5, 'p': 50},
    {'id': 3, 'name': "Snack Big Sheet",   'w': 0.2, 'p': 15},
    {'id': 4, 'name': "Kosmetik Bundle",   'w': 0.8, 'p': 80},
    {'id': 5, 'name': "Kaos Oversize",     'w': 0.3, 'p': 35},
    {'id': 6, 'name': "Tumbler Starbucks", 'w': 0.6, 'p': 70},
    {'id': 7, 'name': "Boneka Care Bears", 'w': 1.2, 'p': 100},
    {'id': 8, 'name': "Skincare Set",      'w': 1.5, 'p': 120},
    {'id': 9, 'name': "Keripik Bulk",      'w': 2.0, 'p': 40},
    {'id': 10,'name': "Koper Kabin Kecil", 'w': 3.0, 'p': 200},
]

kapasitas = 5.0 
profit_maks, daftar_barang = solve_knapsack_dp(kapasitas, items_data)

# --- OUTPUT ---
print(f"Nilai Maksimum: Rp {profit_maks}.000")

print("Item Terpilih:")
total_berat = 0
for item in daftar_barang:
    print(f"- {item['name']}")
    total_berat += item['w']

print(f"Total Berat: {total_berat} Kg")