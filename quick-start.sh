#!/bin/bash
# Plane Manager 빠른 설치 스크립트

echo "🚀 Plane Manager 빠른 설치 시작"
echo "================================"

# 1. 설정 파일 생성
if [ ! -f "plane_config.json" ]; then
    echo ""
    echo "📝 Plane 정보를 입력하세요:"

    read -p "Plane URL (예: http://plane.company.com): " PLANE_URL
    read -p "API Token (plane_api_로 시작): " API_TOKEN
    read -p "Workspace Slug: " WORKSPACE
    read -p "Project ID (UUID): " PROJECT_ID

    cat > plane_config.json << EOF
{
  "plane_url": "$PLANE_URL",
  "api_token": "$API_TOKEN",
  "workspace": "$WORKSPACE",
  "project_id": "$PROJECT_ID",

  "status_patterns": {
    "done": ["[완료]", "[Done]", "[Completed]"],
    "in progress": ["[진행중]", "[WIP]", "[In Progress]"],
    "backlog": ["[예정]", "[TODO]", "[Planned]"]
  },

  "daily_update": {
    "morning": "09:00",
    "evening": "18:00",
    "timezone": "Asia/Seoul"
  }
}
EOF
    echo "✅ plane_config.json 생성 완료"
else
    echo "⚠️  plane_config.json이 이미 있습니다."
fi

# 2. 실행 권한 부여
chmod +x plane_manager.py auto_update.py

# 3. 테스트 실행
echo ""
echo "🔍 연결 테스트 중..."
python3 plane_manager.py status

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Plane Manager 설치 완료!"
    echo ""
    echo "📖 사용법:"
    echo "  - 상태 확인: python3 plane_manager.py status"
    echo "  - 리포트 생성: python3 plane_manager.py report"
    echo "  - 상태 업데이트: python3 auto_update.py --once"
    echo ""
    echo "💡 다른 프로젝트에 적용하려면:"
    echo "  1. plane-manager 폴더를 복사"
    echo "  2. quick-start.sh 실행"
else
    echo ""
    echo "❌ 연결 실패. 설정을 확인하세요:"
    echo "  - API 토큰이 올바른가?"
    echo "  - Plane URL이 접근 가능한가?"
    echo "  - Workspace와 Project ID가 정확한가?"
fi