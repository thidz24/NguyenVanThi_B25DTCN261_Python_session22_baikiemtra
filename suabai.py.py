import logging

# [FIX 2.1.2] Đổi sang DEBUG để hiển thị đầy đủ các mức log từ DEBUG → ERROR
logging.basicConfig(
    level=logging.DEBUG,          # ← thay từ logging.INFO sang logging.DEBUG
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)


def get_discount_rate(tier: str, quantity: int) -> float:
    """Trả về tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng"""
    logger.debug(f"Đang tính toán chiết khấu cho hạng {tier} với số lượng {quantity}")

    # Nguyên tắc Fail Fast: lỗi phải nổ tại nguồn, không được phép im lặng thất bại
    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    # Xác định tỷ lệ chiết khấu cơ bản theo hạng thành viên
    if tier == "silver":
        rate = 0.05
    elif tier == "gold":
        rate = 0.10
    elif tier == "diamond":
        rate = 0.15
    else:
        rate = 0.0

    # Dùng += để CỘNG THÊM vào rate hiện tại, không ghi đè (= 0.05 là sai)
    if quantity >= 50:
        rate += 0.05   # rate += 0.05  thay vì  rate = 0.05

    return rate


def calculate_agency_total(price: float, quantity: int, tier: str) -> float:
    """Tính tổng tiền sau chiết khấu cho đại lý"""
    if price < 0:
        raise ValueError("Đơn giá không được âm")

    rate = get_discount_rate(tier, quantity)   # có thể raise ValueError nếu quantity <= 0
    final_price = price * (1 - rate) * quantity
    logger.info(f"Kết quả: Tổng tiền = {final_price}")
    return final_price


if __name__ == "__main__":
    # Case 1: gold, qty=50 → rate = 0.10 + 0.05 = 0.15 → 100 * 0.85 * 50 = 4250.0
    result1 = calculate_agency_total(100, 50, "gold")
    print(f"[Case 1] gold  / qty=50  → {result1}")   # kỳ vọng: 4250.0

    # Case 2: quantity âm → raise ValueError (không còn trả 0.0 im lặng)
    try:
        calculate_agency_total(100, -5, "silver")
    except ValueError as e:
        print(f"[Case 2] Bắt được lỗi hợp lệ: {e}")   # kỳ vọng: Quantity must be positive
