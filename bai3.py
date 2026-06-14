import logging

logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def display_matches(match_list):
    """
    Hiển thị danh sách các trận đấu.
    Args:
        match_list (list): Danh sách chứa các dictionary thông tin trận đấu.
    Returns: None
    """
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return
        
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    
    for m in match_list:
        try:
            score_str = f"{m['score_a']}-{m['score_b']}"
            print(f"{m['match_id']:<10} | {m['team_a']:<15} | {m['team_b']:<15} | {score_str:<7} | {m['status']}")
        except KeyError:
            logging.error(f"Missing data key in match {m.get('match_id', 'Unknown')}")

def add_match(match_list):
    """
    Thêm một trận đấu mới vào hệ thống.
    Args:
        match_list (list): Danh sách chứa các dictionary thông tin trận đấu.
    Returns: None
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("\nMã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return
        
    for m in match_list:
        if m["match_id"] == match_id:
            print(f"\nLỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return
            
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    
    if not team_a or not team_b:
        print("\nTên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return
        
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def update_score(match_list):
    """
    Cập nhật tỷ số cho một trận đấu đã có.
    Args:
        match_list (list): Danh sách chứa các dictionary thông tin trận đấu.
    Returns: None
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for m in match_list:
        if m["match_id"] == match_id:
            target_match = m
            break
            
    if not target_match:
        print(f"\nKhông tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return
        
    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    def get_score_input(prompt):
        while True:
            score_input = input(prompt)
            try:
                score = int(score_input)
                if score < 0:
                    print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                    logging.error(f"Negative score input detected: {score}")
                    continue
                return score
            except ValueError:
                print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
                logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{score_input}'")

    score_a = get_score_input("Nhập điểm Đội A: ")
    score_b = get_score_input("Nhập điểm Đội B: ")
    
    if score_a == 0 and score_b == 0:
        confirm = input("\nTỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != 'y':
            target_match["score_a"] = score_a
            target_match["score_b"] = score_b
            print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
            logging.info(f"Match {match_id} score updated successfully")
            return
            
    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = "Completed"
    
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def determine_winner(match):
    """
    Xác định đội chiến thắng trong một trận đấu.
    Args:
        match (dict): Từ điển chứa thông tin của một trận đấu.
    Returns: Tên đội thắng, "Draw", hoặc "Not Started"
    """
    if match.get("status") == "Pending":
        return "Not Started"
        
    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)
    
    if score_a > score_b:
        return match.get("team_a")
    elif score_b > score_a:
        return match.get("team_b")
    else:
        return "Draw"

def generate_report(match_list):
    """
    Xuất báo cáo thống kê các trận đấu đã hoàn thành.
    Args:
        match_list (list): Danh sách chứa các dictionary thông tin trận đấu.
    Returns: None
    """
    logging.info("User generated tournament report.")
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    
    completed_count = 0
    for m in match_list:
        if m.get("status") == "Completed":
            winner = determine_winner(m)
            print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_matches(matches)
        elif choice == '2':
            add_match(matches)
        elif choice == '3':
            update_score(matches)
        elif choice == '4':
            generate_report(matches)
        elif choice == '5':
            logging.info("System closed.")
            print("Hệ thống đã đóng.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
            logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()