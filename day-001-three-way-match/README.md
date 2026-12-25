# Day 1: Three-Way Invoice Match

Checks each vendor invoice line against the purchase order and the goods receipt, then says how much is safe to pay and how much to hold.

It catches higher rates than the PO, a different GST rate, billing for rejected or undelivered material, items that were never ordered, and the same invoice sent twice with a slightly changed number.

## Run it

```bash
python three_way_match.py
python three_way_match.py po.csv grn.csv invoices.csv
```

## Sample result

```
Invoice   Item                 Claimed     Payable        Hold  Result
AC-0451   Cement OPC 53        258,420     249,806       8,614  Billed 600, only 580 accepted and unpaid
BS/778    TMT 12mm             710,950     690,300      20,650  Rate 60.25 above PO rate 58.50
BS/778    TMT 16mm             613,836     613,836           0  OK
GA-19     20mm aggregate       342,200     304,500      37,700  GST 18% but PO says 5%
AC 451    Cement OPC 53        258,420           0     258,420  Duplicate invoice
GA-20     Loading charges       10,030           0      10,030  Item not on PO

Claimed Rs 2,193,856 | Pay Rs 1,858,442 | Hold Rs 335,414
```

## How it decides

Payable = the lower of billed quantity and accepted unpaid quantity × the lower of billed rate and PO rate, plus GST at the lower of the two rates. A GST mismatch still needs a corrected invoice or PO before payment.

Invoice lines are processed in file order. Duplicate checks cover the file you give it, not invoices paid earlier.
