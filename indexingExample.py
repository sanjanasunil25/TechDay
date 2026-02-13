import numpy as np
seats = np.zeros((10, 10), dtype=int)

seats[0, 1] = 1
seats[2, 3] = 1
seats[2, 5] = 1
seats[4, 7] = 1
seats[2, 8] = 1

print("Seat Matrix:\n", seats)

total_booked = np.sum(seats)
print("Total booked seats:", total_booked)

third_row_booked = np.sum(seats[2])
print("Booked seats in 3rd row:", third_row_booked)