# Full Name: JUNE NIEL C. RESABA
full_name = "JUNE NIEL C. RESABA"

# Step 1: Clean the name — keep only letters A-Z, remove spaces, dots, etc.
clean_chars = []
for char in full_name.upper():
    if char.isalpha():  # Keep ONLY letters, exclude symbols/numbers/spaces
        clean_chars.append(char)

# Step 2: Remove duplicates
unsorted_array = []
for char in clean_chars:
    if char not in unsorted_array:
        unsorted_array.append(char)

# Step 3: Bubble Sort function
def bubble_sort(arr):
    # Make a copy so we don't change the original unsorted array
    arr_copy = arr.copy()
    n = len(arr_copy)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                # Swap
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
    return arr_copy

# Step 4: Get sorted array
sorted_array = bubble_sort(unsorted_array)

# Step 5: Display results
print("=" * 50)
print("FULL NAME:", full_name)
print("=" * 50)
print("UNSORTED ARRAY (no duplicates):", unsorted_array)
print("SORTED ARRAY (alphabetical order):", sorted_array)
print("=" * 50)
