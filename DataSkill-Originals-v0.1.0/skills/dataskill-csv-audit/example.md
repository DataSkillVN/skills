# Kiểm tra chất lượng CSV

## Đề bài

Chạy python scripts/audit.py sample.csv --key id

## Kết quả mẫu

4 bản ghi, 3 đúng độ rộng, bản ghi số 5 lệch cột, 1 ô trống ở cột city và 1 khóa lặp.

## Request

Run python scripts/audit.py sample.csv --key id

## Sample result

4 records, 3 width-valid, record 5 malformed, one missing city and one repeated key.
