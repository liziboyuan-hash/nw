import argparse
from pathlib import Path
from typing import List, Dict, Optional, Tuple


def parse_prediction_file(path: str) -> List[Dict]:
    path_obj = Path(path)
    if not path_obj.exists():
        raise FileNotFoundError(f"文件不存在: {path}")

    schools = []
    with path_obj.open('r', encoding='utf-8') as f:
        first_line = f.readline().strip()
        if not first_line:
            return schools

        try:
            total = int(first_line)
        except ValueError:
            raise ValueError(f"文件第一行应为学校数量，但解析失败: {first_line}")

        for _ in range(total):
            header = f.readline().strip()
            if not header:
                break
            school_name, count_text = header.rsplit(maxsplit=1)
            try:
                major_count = int(count_text)
            except ValueError:
                raise ValueError(f"学校行格式错误: {header}")

            majors = []
            for _ in range(major_count):
                line = f.readline().strip()
                if not line:
                    break
                parts = line.rsplit(maxsplit=6)
                if len(parts) < 7:
                    raise ValueError(f"专业行格式错误: {line}")
                major_name = parts[0]
                rank_numbers = [int(x) for x in parts[1:6]]
                percentage = parts[6]
                majors.append({
                    'major': major_name,
                    'ranks': rank_numbers,
                    'percentage': percentage,
                })

            schools.append({
                'school_name': school_name,
                'major_count': major_count,
                'majors': majors,
            })

    return schools


def find_school(schools: List[Dict], query: str) -> List[Dict]:
    query_lower = query.lower()
    return [item for item in schools if query_lower in item['school_name'].lower()]


def query_university_by_major(
    major: Optional[int],
    school_name: str,
    li_path: str = './data/福建高考预测(理).txt',
    wen_path: str = './data/福建高考预测(文).txt',
) -> List[Tuple[str, Dict]]:
    """根据学校名查询理科/文科预测数据。

    Args:
        major: 0=理科, 1=文科, None=同时查询两者。
        school_name: 要查询的学校名称，可部分匹配。
        li_path: 理科预测文件路径。
        wen_path: 文科预测文件路径。

    Returns:
        List of tuples: [(科目, school_dict), ...]
    """
    results = []
    if major in (None, 0):
        try:
            schools_li = parse_prediction_file(li_path)
            matches_li = find_school(schools_li, school_name)
            results.extend([('理科', item) for item in matches_li])
        except Exception:
            pass
    if major in (None, 1):
        try:
            schools_wen = parse_prediction_file(wen_path)
            matches_wen = find_school(schools_wen, school_name)
            results.extend([('文科', item) for item in matches_wen])
        except Exception:
            pass
    return results


def format_school_info(school: Dict) -> str:
    lines = [
        f"学校: {school['school_name']}",
        f"专业数量: {school['major_count']}",
    ]
    for major in school['majors']:
        ranks_text = ' '.join(str(x) for x in major['ranks'])
        lines.append(f"  {major['major']}  {ranks_text}  {major['percentage']}")
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='根据大学名称查询专业和录取位次')
    parser.add_argument('school', help='要查询的大学名称，可以部分匹配')
    parser.add_argument('--major', type=int, choices=[0, 1], help='0=理科, 1=文科')
    parser.add_argument('--li', default='./data/福建高考预测(理).txt', help='理科预测文件路径')
    parser.add_argument('--wen', default='./data/福建高考预测(文).txt', help='文科预测文件路径')
    args = parser.parse_args()

    matches = query_university_by_major(args.major, args.school, args.li, args.wen)
    if not matches:
        print(f"未找到与 '{args.school}' 匹配的学校。")
        return

    for source_name, school in matches:
        print(f"=== {source_name} ===")
        print(format_school_info(school))
        print()


if __name__ == '__main__':
    results = query_university_by_major(0, "北京大学")
    for subject, school in results:
        print(subject, school)