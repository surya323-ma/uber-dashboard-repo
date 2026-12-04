# DAX Measures

```DAX
Total Bookings = COUNTROWS(Sheet1)
Successful Bookings = CALCULATE([Total Bookings], Sheet1[Booking Status] = "Completed")
Cancelled by Customer = CALCULATE([Total Bookings], Sheet1[Booking Status] = "Cancelled by Customer")
Cancelled by Driver = CALCULATE([Total Bookings], Sheet1[Booking Status] = "Cancelled by Driver")
No Driver Found = CALCULATE([Total Bookings], Sheet1[Booking Status] = "No Driver Found")
Booking Revenue = CALCULATE(SUM(Sheet1[Booking Value]), Sheet1[Booking Status] = "Completed")
Avg Booking Value = DIVIDE([Booking Revenue], [Successful Bookings])
Success Rate % = DIVIDE([Successful Bookings], [Total Bookings])
Cancellation Rate % = DIVIDE([Cancelled by Customer] + [Cancelled by Driver], [Total Bookings])
Revenue at Risk = ([Total Bookings] - [Successful Bookings]) * [Avg Booking Value]
Avg Ride Distance = CALCULATE(AVERAGE(Sheet1[Ride Distance]), Sheet1[Booking Status] = "Completed")
Avg Customer Rating = AVERAGE(Sheet1[Customer Rating])
Revenue MoM % =
VAR Prev = CALCULATE([Booking Revenue], DATEADD(Sheet1[Date], -1, MONTH))
RETURN DIVIDE([Booking Revenue] - Prev, Prev)
```
