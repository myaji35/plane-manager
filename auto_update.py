#!/usr/bin/env python3
"""
Plane 자동 업데이트 스크립트
매일 오전/오후에 자동으로 이슈 상태를 업데이트하고 리포트를 생성합니다.
"""

import json
import time
from datetime import datetime
from plane_manager import PlaneManager

try:
    import schedule
    SCHEDULE_AVAILABLE = True
except ImportError:
    SCHEDULE_AVAILABLE = False
    print("⚠️  schedule 모듈이 없습니다. --once 옵션만 사용 가능합니다.")

def load_config(config_path="plane_config.json"):
    """설정 파일 로드"""
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def morning_update():
    """오전 업데이트 작업"""
    print(f"\n🌅 오전 업데이트 시작 - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("━" * 50)

    manager = PlaneManager()

    # 1. 이슈 상태 업데이트
    if 'status_patterns' in manager.config:
        results = manager.update_issues_by_pattern(manager.config['status_patterns'])
        print(f"✅ 상태 업데이트: {results['updated']}개 완료")

    # 2. 오전 리포트 생성
    report = manager.generate_status_report()

    # 3. 메인 이슈에 코멘트 추가 (옵션)
    if 'main_issue_id' in manager.config:
        morning_comment = f"""## ☀️ 오전 데일리 업데이트
**시간**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

{report}

### 오늘의 목표
- [ ] Story 진행 상황 점검
- [ ] 블로커 이슈 확인
- [ ] 우선순위 재조정
"""
        manager.add_comment(manager.config['main_issue_id'], morning_comment)
        print("✅ 오전 리포트 댓글 추가 완료")

    print(report)
    print("━" * 50)

def evening_update():
    """오후 업데이트 작업"""
    print(f"\n🌆 오후 업데이트 시작 - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("━" * 50)

    manager = PlaneManager()

    # 1. 이슈 상태 업데이트
    if 'status_patterns' in manager.config:
        results = manager.update_issues_by_pattern(manager.config['status_patterns'])
        print(f"✅ 상태 업데이트: {results['updated']}개 완료")

    # 2. 오후 리포트 생성
    report = manager.generate_status_report()

    # 3. 진행률 계산
    issues = manager.get_all_issues()
    done_count = sum(1 for issue in issues if 'done' in str(issue.get('state', '')).lower())
    progress = (done_count / len(issues)) * 100 if issues else 0

    # 4. 메인 이슈에 코멘트 추가 (옵션)
    if 'main_issue_id' in manager.config:
        evening_comment = f"""## 🌙 오후 데일리 업데이트
**시간**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

{report}

### 오늘의 성과
- 완료된 이슈: {done_count}개
- 전체 진행률: {progress:.1f}%

### 내일 할 일
- 진행중인 이슈 완료
- 새로운 Story 시작
"""
        manager.add_comment(manager.config['main_issue_id'], evening_comment)
        print("✅ 오후 리포트 댓글 추가 완료")

    print(report)
    print(f"\n📊 오늘의 진행률: {progress:.1f}%")
    print("━" * 50)

def run_once():
    """즉시 한 번 실행 (테스트용)"""
    config = load_config()

    print("🔄 수동 업데이트 실행")
    manager = PlaneManager()

    # 상태 업데이트
    if 'status_patterns' in manager.config:
        results = manager.update_issues_by_pattern(manager.config['status_patterns'])
        print(f"✅ 업데이트 완료: {results['updated']}개")

    # 리포트 생성
    report = manager.generate_status_report()
    print(report)

def main():
    """메인 스케줄러"""
    config = load_config()

    # 스케줄 설정
    morning_time = config.get('daily_update', {}).get('morning', '09:00')
    evening_time = config.get('daily_update', {}).get('evening', '18:00')

    print(f"""
🤖 Plane 자동 업데이트 스케줄러
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
오전 업데이트: {morning_time}
오후 업데이트: {evening_time}
프로젝트: {config.get('workspace')}/{config.get('project_id')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

실행 옵션:
1. 자동 스케줄 실행 (기본)
2. 즉시 한 번 실행 (--once 옵션)
""")

    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--once':
        run_once()
    else:
        if not SCHEDULE_AVAILABLE:
            print("❌ schedule 모듈이 설치되지 않았습니다.")
            print("   pip3 install --user schedule 명령으로 설치하거나")
            print("   --once 옵션으로 수동 실행하세요.")
            sys.exit(1)

        # 스케줄 등록
        schedule.every().day.at(morning_time).do(morning_update)
        schedule.every().day.at(evening_time).do(evening_update)

        print("⏰ 스케줄러 실행중... (Ctrl+C로 종료)")

        # 스케줄 실행
        while True:
            schedule.run_pending()
            time.sleep(60)  # 1분마다 체크

if __name__ == "__main__":
    main()