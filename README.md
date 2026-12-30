# Silvermoon 777 Bar and Lounge: Food Ordering and Billing

A command-line point-of-sale program for taking restaurant orders, editing them, and generating itemized bills with discounts, GST, and cash handling. Completed bills are saved to a text file for record keeping.

## Features

- **Menu browsing:** Items are organized into sections (Soup, Salads, Vegetarian and Non-Vegetarian Appetizers, Pulao/Biryani/Noodles, Desserts, Beverages, Tandoori Breads, Vegetarian and Non-Vegetarian Main Course, Sizzlers, and 777 Signature Appetizers), with prices shown in rupees.
- **Order placement:** Choose a section, choose an item, and enter a quantity. Adding an item that is already in the order increases its quantity instead of creating a duplicate line.
- **Order editing:** Change the quantity of any item, or set it to 0 to remove it.
- **Bill preview:** View the current bill at any time, without a discount.
- **Checkout:**
  - Apply a discount from 0 to 100 percent.
  - Calculate a 5% GST on the discounted amount.
  - Accept cash (with change calculation) or other payment methods.
  - Confirm before saving.
- **Bill records:** Each completed bill is appended to `bills.txt` with the items, subtotal, discount, GST, total, and payment details.
- **Safe exit:** If an unpaid order exists, the program asks for confirmation before discarding it.

### Input rules

- Menu choices must be whole numbers within the displayed range. Invalid entries prompt you to try again.
- Quantities must be between 1 and 999.
- Cash received must cover the total and be less than one billion.

## Sample Bill

```
SILVERMOON 777 BAR AND LOUNGE
------------------------------
Chicken Biryani (Raita) x 2 - Rs. 700.00
Masala Soft Drinks x 2 - Rs. 180.00
------------------------------
Subtotal: Rs. 880.00
Discount: 10% - Rs. 88.00
GST: 5% - Rs. 39.60
Total: Rs. 831.60
```

## Limitations

- Orders exist only in memory during a session; unpaid orders are lost when the program exits.
- The menu is hard-coded and must be edited in the source file.
- There is no user login, staff tracking, or receipt printing.
- Discount percentage applies to the whole bill; item-level discounts are not supported.

## License

Add your preferred license here (for example, MIT).
