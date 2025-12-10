#!/usr/bin/env python3
"""
Plane Manager - 범용 Plane 프로젝트 관리 도구
다양한 프로젝트에서 재사용 가능한 Plane API 관리 유틸리티
"""

import urllib.request
import json
import os
import sys
from datetime import datetime
from typing import Dict, List, Optional, Any

class PlaneManager:
    def __init__(self, config_path: str = "plane_config.json"):
        """Plane 관리자 초기화"""
        self.config_path = config_path
        self.config = self.load_config()

        # API 설정
        self.plane_url = self.config.get("plane_url")
        self.api_token = self.config.get("api_token")
        self.workspace = self.config.get("workspace")
        self.project_id = self.config.get("project_id")

        # 상태 매핑
        self.state_mapping = {}

    def load_config(self) -> Dict:
        """설정 파일 로드"""
        if not os.path.exists(self.config_path):
            print(f"⚠️  설정 파일이 없습니다: {self.config_path}")
            print("plane_config.json 파일을 먼저 생성하세요.")
            sys.exit(1)

        with open(self.config_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def api_request(self, endpoint: str, method: str = 'GET', data: Optional[Dict] = None) -> Any:
        """Plane API 요청 처리"""
        url = f"{self.plane_url}{endpoint}"

        try:
            if data:
                json_data = json.dumps(data, ensure_ascii=False).encode('utf-8')
                request = urllib.request.Request(url, data=json_data, method=method)
            else:
                request = urllib.request.Request(url, method=method)

            request.add_header('X-API-Key', self.api_token)
            request.add_header('Content-Type', 'application/json')

            with urllib.request.urlopen(request) as response:
                if response.getcode() in [200, 201]:
                    return json.loads(response.read().decode('utf-8'))
                else:
                    return None
        except Exception as e:
            print(f"❌ API 요청 실패: {e}")
            return None

    def get_project_states(self) -> List[Dict]:
        """프로젝트 상태 목록 조회"""
        endpoint = f"/api/v1/workspaces/{self.workspace}/projects/{self.project_id}/states/"
        states = self.api_request(endpoint)

        if states:
            # states가 리스트인 경우와 딕셔너리인 경우 모두 처리
            if isinstance(states, list):
                return states
            elif isinstance(states, dict) and 'results' in states:
                return states['results']
        return []

    def get_all_issues(self) -> List[Dict]:
        """모든 이슈 조회"""
        endpoint = f"/api/v1/workspaces/{self.workspace}/projects/{self.project_id}/issues/"
        response = self.api_request(endpoint)

        if response:
            if isinstance(response, list):
                return response
            elif isinstance(response, dict) and 'results' in response:
                return response['results']
        return []

    def create_issue(self, issue_data: Dict) -> Optional[str]:
        """이슈 생성"""
        endpoint = f"/api/v1/workspaces/{self.workspace}/projects/{self.project_id}/issues/"
        result = self.api_request(endpoint, method='POST', data=issue_data)

        if result:
            return result.get('id')
        return None

    def update_issue(self, issue_id: str, update_data: Dict) -> bool:
        """이슈 업데이트"""
        endpoint = f"/api/v1/workspaces/{self.workspace}/projects/{self.project_id}/issues/{issue_id}/"
        result = self.api_request(endpoint, method='PATCH', data=update_data)
        return result is not None

    def add_comment(self, issue_id: str, comment: str) -> bool:
        """이슈에 코멘트 추가"""
        endpoint = f"/api/v1/workspaces/{self.workspace}/projects/{self.project_id}/issues/{issue_id}/comments/"
        data = {"comment_html": comment}
        result = self.api_request(endpoint, method='POST', data=data)
        return result is not None

    def bulk_create_issues(self, issues: List[Dict]) -> Dict[str, int]:
        """다수의 이슈를 일괄 생성"""
        results = {"success": 0, "failed": 0}

        for issue in issues:
            issue_id = self.create_issue(issue)
            if issue_id:
                print(f"✅ {issue['name'][:40]}... 생성됨")
                results["success"] += 1
            else:
                print(f"❌ {issue['name'][:40]}... 실패")
                results["failed"] += 1

        return results

    def update_issues_by_pattern(self, patterns: Dict[str, List[str]]) -> Dict[str, int]:
        """패턴에 따라 이슈 상태 일괄 업데이트"""
        issues = self.get_all_issues()
        states = self.get_project_states()

        # 상태 매핑
        state_map = {}
        for state in states:
            state_name = state.get('name', '').lower()
            state_map[state_name] = state.get('id')

        results = {"updated": 0, "skipped": 0}

        for issue in issues:
            issue_name = issue.get('name', '')
            issue_id = issue.get('id')

            for status, name_patterns in patterns.items():
                for pattern in name_patterns:
                    if pattern in issue_name:
                        state_id = state_map.get(status.lower())
                        if state_id:
                            success = self.update_issue(issue_id, {"state": state_id})
                            if success:
                                print(f"✅ {issue_name[:40]}... → {status}")
                                results["updated"] += 1
                            else:
                                results["skipped"] += 1
                        break

        return results

    def generate_status_report(self) -> str:
        """프로젝트 상태 리포트 생성"""
        issues = self.get_all_issues()
        states = self.get_project_states()

        # 상태별 이슈 카운트
        state_count = {}
        for state in states:
            state_count[state.get('name', 'Unknown')] = 0

        for issue in issues:
            state_name = 'Unknown'
            for state in states:
                if state.get('id') == issue.get('state'):
                    state_name = state.get('name', 'Unknown')
                    break
            state_count[state_name] = state_count.get(state_name, 0) + 1

        # 리포트 생성
        report = f"""## 📊 프로젝트 상태 리포트
**프로젝트**: {self.workspace}/{self.project_id}
**업데이트**: {datetime.now().strftime('%Y-%m-%d %H:%M')}
**총 이슈**: {len(issues)}개

### 상태별 분포
"""
        for state, count in state_count.items():
            if count > 0:
                percentage = (count / len(issues)) * 100
                bar = '█' * int(percentage / 5) + '░' * (20 - int(percentage / 5))
                report += f"- **{state}**: {count}개 ({percentage:.1f}%) {bar}\n"

        return report

# CLI 명령어 처리
def main():
    import argparse

    parser = argparse.ArgumentParser(description='Plane 프로젝트 관리 도구')
    parser.add_argument('command', choices=['status', 'report', 'update', 'create'],
                      help='실행할 명령')
    parser.add_argument('--config', default='plane_config.json',
                      help='설정 파일 경로')

    args = parser.parse_args()

    manager = PlaneManager(args.config)

    if args.command == 'status':
        # 프로젝트 상태 확인
        issues = manager.get_all_issues()
        print(f"📋 총 {len(issues)}개 이슈")
        for issue in issues[:10]:  # 최근 10개만 표시
            print(f"  - {issue.get('name', 'Unknown')[:50]}")

    elif args.command == 'report':
        # 상태 리포트 생성
        report = manager.generate_status_report()
        print(report)

    elif args.command == 'update':
        # 설정 파일에 정의된 패턴으로 업데이트
        if 'status_patterns' in manager.config:
            results = manager.update_issues_by_pattern(manager.config['status_patterns'])
            print(f"✅ 업데이트: {results['updated']}개, 스킵: {results['skipped']}개")

    elif args.command == 'create':
        # 설정 파일에 정의된 이슈 생성
        if 'issues_to_create' in manager.config:
            results = manager.bulk_create_issues(manager.config['issues_to_create'])
            print(f"✅ 생성: {results['success']}개, 실패: {results['failed']}개")

if __name__ == "__main__":
    main()