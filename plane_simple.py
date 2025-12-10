#!/usr/bin/env python3
"""
Plane Simple - 프로젝트 ID만으로 간편하게 사용하는 Plane 관리 도구
토큰은 환경변수나 기본 설정에서 읽어옴
"""

import os
import sys
import json
from plane_manager import PlaneManager

# 기본 설정 (사용자별로 수정)
DEFAULT_CONFIG = {
    "plane_url": "http://34.158.192.195",
    "api_token": "plane_api_b3f5a2722d364436a58141d501e277c0",
    "workspace": "testgraph",

    # 기본 상태 패턴 (모든 프로젝트 공통)
    "status_patterns": {
        "done": [
            "[완료]", "[Done]", "[Completed]", "[Merged]",
            "[Deployed]", "[Released]", "[Closed]", "✅"
        ],
        "in progress": [
            "[진행중]", "[WIP]", "[In Progress]", "[Working]",
            "[Dev]", "[Testing]", "[Review]", "🔧", "[Bug]", "[Task]"
        ],
        "backlog": [
            "[예정]", "[TODO]", "[Planned]", "[Backlog]",
            "[Feature]", "[Enhancement]", "[Research]", "📝", "[Epic"
        ]
    }
}

def get_config(project_id=None):
    """프로젝트 ID로 설정 생성"""
    config = DEFAULT_CONFIG.copy()

    # 환경변수에서 토큰 읽기 (우선순위)
    if os.getenv('PLANE_API_TOKEN'):
        config['api_token'] = os.getenv('PLANE_API_TOKEN')

    if os.getenv('PLANE_URL'):
        config['plane_url'] = os.getenv('PLANE_URL')

    if os.getenv('PLANE_WORKSPACE'):
        config['workspace'] = os.getenv('PLANE_WORKSPACE')

    # 프로젝트 ID 설정
    if project_id:
        config['project_id'] = project_id
    elif os.getenv('PLANE_PROJECT_ID'):
        config['project_id'] = os.getenv('PLANE_PROJECT_ID')
    else:
        print("❌ 프로젝트 ID를 지정하세요:")
        print("   plane-simple <project-id> <command>")
        print("   또는 환경변수 설정: export PLANE_PROJECT_ID=xxx")
        sys.exit(1)

    return config

def main():
    """메인 함수"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Plane Simple - 프로젝트 ID만으로 간편 관리',
        usage='%(prog)s <project-id> <command> [options]'
    )

    parser.add_argument('project_id',
                      help='프로젝트 ID (UUID) 또는 "default"를 사용')
    parser.add_argument('command',
                      choices=['status', 'report', 'update', 'list'],
                      help='실행할 명령')

    args = parser.parse_args()

    # 프로젝트 ID가 'default'면 환경변수 사용
    project_id = None if args.project_id == 'default' else args.project_id

    # 설정 생성
    config = get_config(project_id)

    # 임시 설정 파일 생성
    temp_config = '/tmp/plane_temp_config.json'
    with open(temp_config, 'w') as f:
        json.dump(config, f)

    # PlaneManager 실행
    manager = PlaneManager(temp_config)

    if args.command == 'status':
        issues = manager.get_all_issues()
        print(f"\n📋 프로젝트: {config['project_id'][:8]}...")
        print(f"총 이슈: {len(issues)}개\n")
        for issue in issues[:10]:
            print(f"  - {issue.get('name', 'Unknown')[:50]}")

    elif args.command == 'report':
        report = manager.generate_status_report()
        print(report)

    elif args.command == 'update':
        results = manager.update_issues_by_pattern(config['status_patterns'])
        print(f"\n✅ 업데이트 완료")
        print(f"  - 변경: {results['updated']}개")
        print(f"  - 유지: {results['skipped']}개")

    elif args.command == 'list':
        issues = manager.get_all_issues()
        states = manager.get_project_states()

        state_map = {}
        for state in states:
            state_map[state.get('id')] = state.get('name', 'Unknown')

        print(f"\n📋 전체 이슈 목록 ({len(issues)}개)")
        print("=" * 60)

        for state_name in ['Done', 'In Progress', 'Backlog']:
            filtered = [i for i in issues
                       if state_name.lower() in state_map.get(i.get('state'), '').lower()]

            if filtered:
                print(f"\n{state_name} ({len(filtered)}개)")
                print("-" * 40)
                for issue in filtered:
                    seq_id = issue.get('sequence_id', '?')
                    name = issue.get('name', 'Unknown')[:50]
                    print(f"  INSUR-{seq_id}: {name}")

    # 임시 파일 삭제
    os.remove(temp_config)

if __name__ == "__main__":
    main()