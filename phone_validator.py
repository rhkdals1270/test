import re


def validate_phone(phone: str) -> tuple[bool, str]:
    """
    전화번호 유효성 검사

    유효한 형식:
    - 9101112131415       (구분자 없음)
    - 910111-2131415      (하이픈)
    - 910111 2131415      (공백 1개)

    무효한 형식:
    - 910111  2131415     (공백 2개 이상)
    - 910111@2131415      (잘못된 구분자)
    """
    # 유효한 패턴: 숫자, 또는 숫자-하이픈-숫자, 또는 숫자-공백1개-숫자
    pattern = r'^\d+(-\d+|\s\d+)?$'

    if re.match(pattern, phone):
        # 숫자만 추출하여 길이 확인 (7~15자리)
        digits = re.sub(r'\D', '', phone)
        if 7 <= len(digits) <= 15:
            return True, "유효한 전화번호입니다."
        else:
            return False, f"전화번호 자릿수가 올바르지 않습니다. (숫자 {len(digits)}개, 허용: 7~15개)"
    else:
        # 구체적인 오류 원인 찾기
        if re.search(r'\s{2,}', phone):
            return False, "공백이 2개 이상 포함되어 있습니다."
        elif re.search(r'[^0-9\-\s]', phone):
            invalid_chars = re.findall(r'[^0-9\-\s]', phone)
            return False, f"허용되지 않는 문자가 포함되어 있습니다: {set(invalid_chars)}"
        else:
            return False, "올바르지 않은 형식입니다."


def main():
    test_cases = [
        "9101112131415",
        "910111-2131415",
        "910111 2131415",
        "910111  2131415",
        "910111@2131415",
    ]

    print(f"{'전화번호':<25} {'결과':<6} {'사유'}")
    print("-" * 65)
    for phone in test_cases:
        is_valid, message = validate_phone(phone)
        status = "✔ 유효" if is_valid else "✘ 무효"
        print(f"{phone!r:<25} {status:<8} {message}")


if __name__ == "__main__":
    main()
