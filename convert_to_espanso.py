#!/usr/bin/env python3
"""JSON -> Espanso YAML 변환기

JSON 데이터를 Espanso 텍스트 확장 설정 파일(.yml)로 변환합니다.

사용법:
    python convert_to_espanso.py input.json output.yml
    python convert_to_espanso.py input.json output.yml --prefix /
"""

import argparse
import json
import sys


def convert_to_espanso(json_file_path: str, output_file_path: str, prefix: str = "") -> int:
    with open(json_file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 중복 trigger 검증
    triggers = [prefix + item["name"] for item in data]
    duplicates = list({t for t in triggers if triggers.count(t) > 1})
    if duplicates:
        print(f"[경고] 중복된 trigger 발견: {duplicates}", file=sys.stderr)
        print("중복을 제거한 뒤 다시 시도하세요.", file=sys.stderr)
        return 1

    lines = ["matches:"]
    for item in data:
        trigger = prefix + item["name"]
        replace = item["id"]
        lines.append(f'  - trigger: "{trigger}"')
        lines.append(f'    replace: "{replace}"')

    with open(output_file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"변환 완료: {len(data)}개 항목 -> {output_file_path}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="JSON -> Espanso YAML 변환기")
    parser.add_argument("input", help="입력 JSON 파일 경로")
    parser.add_argument("output", help="출력 .yml 파일 경로")
    parser.add_argument("--prefix", default="", help="trigger 앞에 붙일 접두사 (예: /)")
    args = parser.parse_args()

    sys.exit(convert_to_espanso(args.input, args.output, args.prefix))


if __name__ == "__main__":
    main()
