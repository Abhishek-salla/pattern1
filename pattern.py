# Nested For Loop Assignment
# Objective:
# Print a 5x5 checkerboard pattern of asterisks (*) and dots (.)

# Outer loop controls the rows
for row in range(5):

    # Inner loop controls the columns
    for col in range(5):

        # If the sum of row and column indexes is even,
        # print an asterisk (*); otherwise print a dot (.)
        if (row + col) % 2 == 0:
            print("*", end=" ")
        else:
            print(".", end=" ")

    # Move to the next line after each row
    print()