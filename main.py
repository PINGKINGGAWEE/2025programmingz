import streamlit as st
import json
import os
from datetime import datetime
from typing import Dict, List, Tuple

# 페이지 설정
st.set_page_config(
    page_title="화재 분석관 체험 시뮬레이터",
    page_icon="🔥",
    layout="wide"
)

# 세션 상태 초기화
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'main'
if 'building_type' not in st.session_state:
    st.session_state.building_type = None
if 'fire_cause' not in st.session_state:
    st.session_state.fire_cause = None
if 'floor' not in st.session_state:
    st.session_state.floor = None
if 'temperature' not in st.session_state:
    st.session_state.temperature = None
if 'wind_speed' not in st.session_state:
    st.session_state.wind_speed = None
if 'fire_location' not in st.session_state:
    st.session_state.fire_location = None
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = []
if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'total_questions' not in st.session_state:
    st.session_state.total_questions = 0
if 'learning_records' not in st.session_state:
    st.session_state.learning_records = []

# 학습 기록 파일 경로
LEARNING_RECORDS_FILE = 'learning_records.json'

def load_learning_records():
    """학습 기록 불러오기"""
    if os.path.exists(LEARNING_RECORDS_FILE):
        with open(LEARNING_RECORDS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_learning_records(records):
    """학습 기록 저장하기"""
    with open(LEARNING_RECORDS_FILE, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def calculate_risk_score(floor, temperature, wind_speed, fire_location, building_type):
    """위험도 점수 계산"""
    risk = 0
    
    # 층수에 따른 위험도 (높을수록 위험)
    if floor >= 10:
        risk += 30
    elif floor >= 5:
        risk += 20
    else:
        risk += 10
    
    # 온도에 따른 위험도
    if temperature >= 800:
        risk += 30
    elif temperature >= 500:
        risk += 20
    else:
        risk += 10
    
    # 바람세기에 따른 위험도
    if wind_speed >= 10:
        risk += 25
    elif wind_speed >= 5:
        risk += 15
    else:
        risk += 5
    
    # 화재 위치에 따른 위험도
    if fire_location == "1층":
        risk += 15
    elif fire_location == "지하":
        risk += 20
    else:
        risk += 10
    
    # 건물 종류에 따른 위험도
    if building_type == "주거시설":
        risk += 10
    elif building_type == "상업시설":
        risk += 15
    elif building_type == "공장":
        risk += 20
    
    return min(risk, 100)  # 최대 100점

def generate_evacuation_scenario(building_type, fire_cause, floor, fire_location, temperature, wind_speed):
    """대피 시나리오 생성"""
    scenario = {
        "title": f"{building_type} {fire_location} 화재 대피 시나리오",
        "steps": []
    }
    
    # 1단계: 화재 발견 및 신고
    scenario["steps"].append({
        "step": 1,
        "action": "화재 발견 및 신고",
        "description": f"{fire_location}에서 {fire_cause} 화재가 발생했습니다. 즉시 119에 신고하고 주변 사람들에게 알립니다."
    })
    
    # 2단계: 초기 대응
    if fire_cause == "전기":
        scenario["steps"].append({
            "step": 2,
            "action": "전기 차단",
            "description": "전기 화재이므로 먼저 전기 차단기를 내리고, 물을 사용하지 않고 소화기를 사용합니다."
        })
    elif fire_cause == "가스":
        scenario["steps"].append({
            "step": 2,
            "action": "가스 차단",
            "description": "가스 밸브를 잠그고 전기 스위치를 만지지 않습니다. 환기를 시키지 않고 즉시 대피합니다."
        })
    else:
        scenario["steps"].append({
            "step": 2,
            "action": "초기 진압 시도",
            "description": "화재가 작은 경우 소화기로 진압을 시도하되, 3분 이내 진압이 안 되면 즉시 대피합니다."
        })
    
    # 3단계: 대피 경로 선택
    if fire_location == "지하":
        scenario["steps"].append({
            "step": 3,
            "action": "지상으로 대피",
            "description": "지하는 연기가 빠르게 차오르므로 지상으로 빠르게 올라갑니다. 엘리베이터는 절대 사용하지 않습니다."
        })
    elif floor >= 10:
        scenario["steps"].append({
            "step": 3,
            "action": "비상계단 이용",
            "description": f"{floor}층 고층 건물이므로 비상계단을 이용해 아래로 내려갑니다. 옥상으로 올라가 구조를 기다릴 수도 있습니다."
        })
    elif floor >= 5:
        scenario["steps"].append({
            "step": 3,
            "action": "비상계단 이용",
            "description": f"{floor}층 건물이므로 비상계단을 이용해 아래로 내려갑니다. 엘리베이터는 절대 사용하지 않습니다."
        })
    else:
        scenario["steps"].append({
            "step": 3,
            "action": "가장 가까운 출구로 대피",
            "description": "저층 건물이므로 가장 가까운 비상계단이나 출구로 빠르게 대피합니다."
        })
    
    # 4단계: 연기 대응
    if temperature >= 500:
        scenario["steps"].append({
            "step": 4,
            "action": "연기 대응",
            "description": f"온도가 {temperature}°C로 높아 연기가 많이 발생합니다. 바닥에 엎드려 기어서 이동하고, 가능하면 젖은 수건으로 입과 코를 막습니다."
        })
    else:
        scenario["steps"].append({
            "step": 4,
            "action": "연기 대응",
            "description": "연기를 피하기 위해 바닥에 낮게 이동하고, 젖은 수건으로 호흡기를 보호합니다."
        })
    
    # 5단계: 바람세기 고려
    if wind_speed >= 10:
        scenario["steps"].append({
            "step": 5,
            "action": "바람 방향 고려",
            "description": f"바람세기가 {wind_speed}m/s로 강해 화재가 빠르게 확산될 수 있습니다. 바람의 반대 방향으로 대피합니다."
        })
    
    # 6단계: 안전한 장소 도착
    scenario["steps"].append({
        "step": len(scenario["steps"]) + 1,
        "action": "안전한 장소 도착",
        "description": "건물 밖 안전한 장소로 대피한 후, 소방대가 도착할 때까지 대기합니다. 다시 건물 안으로 들어가지 않습니다."
    })
    
    return scenario

def get_fire_prevention_tips(building_type, fire_cause):
    """화재 예방 팁 생성"""
    tips = []
    
    if building_type == "주거시설":
        tips.append("주거시설에서는 주방 화재가 가장 빈번합니다. 가스레인지 사용 후 반드시 확인하세요.")
        tips.append("전기 콘센트 과부하를 주의하세요. 멀티탭 사용을 최소화하세요.")
    elif building_type == "상업시설":
        tips.append("상업시설은 인원이 많아 대피가 어렵습니다. 비상구를 항상 확인하세요.")
        tips.append("전기 배선 점검을 정기적으로 실시하세요.")
    elif building_type == "공장":
        tips.append("공장에서는 화학물질 취급 시 특별한 주의가 필요합니다.")
        tips.append("작업 후 전기 설비를 반드시 차단하세요.")
    
    if fire_cause == "전기":
        tips.append("전기 화재는 초기 진압이 중요합니다. 소화기를 항상 준비하세요.")
    elif fire_cause == "가스":
        tips.append("가스 누출 시 환기를 시키고 전기 스위치를 만지지 마세요.")
    elif fire_cause == "담배":
        tips.append("흡연 후 담배꽁초를 완전히 끄고 버리세요.")
    
    return tips

def generate_quiz_questions(building_type, fire_cause, floor, fire_location):
    """화재 상황에 맞는 퀴즈 문제 생성"""
    questions = []
    
    # 문제 1: 대피 경로 선택
    if floor >= 5:
        questions.append({
            "question": f"{floor}층 건물에서 화재가 발생했습니다. 가장 안전한 대피 방법은?",
            "options": [
                "엘리베이터를 이용해 빠르게 내려간다",
                "비상계단을 이용해 아래로 내려간다",
                "옥상으로 올라가 구조를 기다린다",
                "화재가 발생한 층으로 가서 진압한다"
            ],
            "correct": 1,
            "explanation": "화재 시 엘리베이터는 정전될 수 있고, 연기가 차올라 위험합니다. 비상계단을 이용하는 것이 가장 안전합니다."
        })
    else:
        questions.append({
            "question": f"{floor}층 건물에서 화재가 발생했습니다. 가장 안전한 대피 방법은?",
            "options": [
                "엘리베이터를 이용해 빠르게 내려간다",
                "비상계단을 이용해 아래로 내려간다",
                "창문으로 뛰어내린다",
                "화재가 발생한 층으로 가서 진압한다"
            ],
            "correct": 1,
            "explanation": "저층 건물이라도 엘리베이터는 위험합니다. 비상계단을 이용하는 것이 가장 안전합니다."
        })
    
    # 문제 2: 연기 대응 (복수 정답 예시)
    questions.append({
        "question": "대피 중 연기를 만났을 때 올바른 행동은?",
        "options": [
            "빠르게 뛰어서 연기를 통과한다",
            "바닥에 엎드려 기어서 이동한다",
            "연기가 없는 곳으로 방향을 바꾼다",
            "물에 수건을 적셔 입과 코를 막고 이동한다"
        ],
        "correct": [1, 3],  # 1번과 3번이 모두 정답
        "explanation": "연기는 위로 올라가므로 바닥에 엎드려 기어서 이동하거나, 젖은 수건으로 호흡기를 보호하는 것이 좋습니다."
    })
    
    # 문제 3: 화재 원인별 대응
    if fire_cause == "전기":
        questions.append({
            "question": "전기 화재가 발생했을 때 가장 올바른 대응은?",
            "options": [
                "물을 뿌려서 끈다",
                "전기를 차단한 후 소화기를 사용한다",
                "바람을 불어서 끈다",
                "그대로 두고 대피한다"
            ],
            "correct": 1,
            "explanation": "전기 화재는 물을 사용하면 감전 위험이 있습니다. 먼저 전기를 차단한 후 소화기를 사용해야 합니다."
        })
    elif fire_cause == "가스":
        questions.append({
            "question": "가스 화재가 발생했을 때 가장 올바른 대응은?",
            "options": [
                "가스 밸브를 잠근다",
                "창문을 열어 환기시킨다",
                "전기 스위치를 켠다",
                "가스 밸브를 잠그고 즉시 대피한다"
            ],
            "correct": 3,
            "explanation": "가스 화재 시 가스 밸브를 잠그고 즉시 대피해야 합니다. 전기 스위치를 켜면 폭발 위험이 있습니다."
        })
    
    # 문제 4: 화재 위치별 대응
    if fire_location == "지하":
        questions.append({
            "question": "지하에서 화재가 발생했을 때 가장 중요한 것은?",
            "options": [
                "지하로 내려가서 진압한다",
                "지상으로 빠르게 올라간다",
                "지하에서 대기한다",
                "연기가 차오르기 전에 대피한다"
            ],
            "correct": 1,
            "explanation": "지하는 연기가 빠르게 차오르고 대피가 어렵습니다. 지상으로 빠르게 올라가는 것이 중요합니다."
        })
    
    # 문제 5: 일반 대피 원칙
    questions.append({
        "question": "화재 발생 시 가장 먼저 해야 할 일은?",
        "options": [
            "119에 신고한다",
            "소화기로 진압을 시도한다",
            "가장 가까운 출구로 대피한다",
            "가족이나 동료를 찾는다"
        ],
        "correct": 0,
        "explanation": "화재 발생 시 가장 먼저 119에 신고하고, 그 다음 안전하게 대피해야 합니다."
    })
    
    return questions[:5]  # 최대 5문제

def show_main_page():
    """메인 화면"""
    st.title("🔥 화재 분석관 체험 시뮬레이터")
    st.markdown("---")
    st.markdown("### 소방관의 화재 분석 업무를 체험해보세요!")
    st.markdown("""
    이 시뮬레이터를 통해:
    - 화재 상황 분석 방법을 배울 수 있습니다
    - 화재 대피 퀴즈를 통해 대응력을 평가받을 수 있습니다
    - 학습 리포트를 통해 성장을 기록할 수 있습니다
    """)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 시작하기", use_container_width=True, type="primary", key="start_btn"):
            st.session_state.current_page = 'select'
            st.rerun()

def show_select_page():
    """화재 유형 선택 화면"""
    st.title("🔥 화재 상황 설정")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("건물 정보")
        building_type = st.selectbox(
            "건물 종류",
            ["주거시설", "상업시설", "공장", "학교", "병원"],
            key="building_type_select"
        )
        
        floor = st.number_input(
            "건물 층수",
            min_value=1,
            max_value=50,
            value=5,
            step=1,
            key="floor_input"
        )
        
        fire_location = st.selectbox(
            "화재 발생 위치",
            ["1층", "중간층", "상층", "지하"],
            key="fire_location_select"
        )
    
    with col2:
        st.subheader("화재 정보")
        fire_cause = st.selectbox(
            "화재 원인",
            ["전기", "가스", "담배", "방화", "기타"],
            key="fire_cause_select"
        )
        
        temperature = st.number_input(
            "화재 온도 (°C)",
            min_value=100,
            max_value=1200,
            value=500,
            step=50,
            key="temperature_input"
        )
        
        wind_speed = st.number_input(
            "바람세기 (m/s)",
            min_value=0.0,
            max_value=20.0,
            value=5.0,
            step=0.5,
            key="wind_speed_input"
        )
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("📊 분석하기", use_container_width=True, type="primary", key="analyze_btn"):
            # 입력값 검증
            validation_errors = []
            
            if not building_type or not fire_cause or not fire_location:
                validation_errors.append("⚠️ 모든 값을 입력해주세요!")
            
            # 숫자 범위 검증
            if floor < 1 or floor > 50:
                validation_errors.append("⚠️ 층수는 1층부터 50층 사이여야 합니다!")
            
            if temperature < 100 or temperature > 1200:
                validation_errors.append("⚠️ 온도는 100°C부터 1200°C 사이여야 합니다!")
            
            if wind_speed < 0 or wind_speed > 20:
                validation_errors.append("⚠️ 바람세기는 0m/s부터 20m/s 사이여야 합니다!")
            
            if validation_errors:
                for error in validation_errors:
                    st.error(error)
            else:
                try:
                    # 세션 상태에 저장
                    st.session_state.building_type = building_type
                    st.session_state.fire_cause = fire_cause
                    st.session_state.floor = floor
                    st.session_state.temperature = temperature
                    st.session_state.wind_speed = wind_speed
                    st.session_state.fire_location = fire_location
                    
                    # 대피 시나리오 생성
                    evacuation_scenario = generate_evacuation_scenario(
                        building_type, fire_cause, floor, fire_location, temperature, wind_speed
                    )
                    st.session_state.evacuation_scenario = evacuation_scenario
                    
                    # 위험도 계산
                    risk_score = calculate_risk_score(
                        floor, temperature, wind_speed, fire_location, building_type
                    )
                    st.session_state.risk_score = risk_score
                    
                    # 퀴즈 문제 생성
                    quiz_questions = generate_quiz_questions(
                        building_type, fire_cause, floor, fire_location
                    )
                    st.session_state.quiz_questions = quiz_questions
                    st.session_state.total_questions = len(quiz_questions)
                    st.session_state.quiz_answers = []
                    st.session_state.quiz_score = 0
                    st.session_state.current_question = 0
                    
                    st.session_state.current_page = 'scenario'  # 시나리오 화면으로 먼저 이동
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ 계산에 문제가 생겼습니다: {str(e)}")
                    st.info("다시 시도해주세요.")
    
    with col1:
        if st.button("🏠 메인으로", use_container_width=True, key="back_main_btn"):
            st.session_state.current_page = 'main'
            st.rerun()

def show_scenario_page():
    """대피 시나리오 화면"""
    st.title("🚨 화재 대피 시나리오")
    st.markdown("---")
    
    if 'evacuation_scenario' in st.session_state:
        scenario = st.session_state.evacuation_scenario
        
        st.subheader(scenario['title'])
        st.markdown("---")
        
        st.info("💡 아래 시나리오를 읽고 이해한 후 퀴즈를 시작하세요!")
        
        for step_data in scenario['steps']:
            with st.container():
                st.markdown(f"### 단계 {step_data['step']}: {step_data['action']}")
                st.markdown(f"{step_data['description']}")
                st.markdown("---")
        
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("📝 퀴즈 시작하기", use_container_width=True, type="primary", key="start_quiz_btn"):
                st.session_state.current_page = 'quiz'
                st.rerun()
        
        with col1:
            if st.button("🔙 뒤로가기", use_container_width=True, key="back_scenario_btn"):
                st.session_state.current_page = 'select'
                st.rerun()
    else:
        st.error("시나리오가 생성되지 않았습니다.")
        if st.button("🔙 뒤로가기", key="back_no_scenario_btn"):
            st.session_state.current_page = 'select'
            st.rerun()

def show_quiz_page():
    """퀴즈 화면"""
    st.title("📝 화재 대피 퀴즈")
    st.markdown("---")
    
    quiz_questions = st.session_state.quiz_questions
    current_q = st.session_state.current_question
    
    if current_q < len(quiz_questions):
        question_data = quiz_questions[current_q]
        
        st.subheader(f"문제 {current_q + 1} / {len(quiz_questions)}")
        st.markdown(f"### {question_data['question']}")
        st.markdown("---")
        
        selected_option = st.radio(
            "답을 선택하세요:",
            question_data['options'],
            key=f"quiz_option_{current_q}"
        )
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("✅ 답안 제출", use_container_width=True, type="primary", key=f"submit_{current_q}"):
                selected_idx = question_data['options'].index(selected_option)
                # correct가 리스트인지 단일 값인지 확인
                if isinstance(question_data['correct'], list):
                    is_correct = selected_idx in question_data['correct']
                else:
                    is_correct = selected_idx == question_data['correct']
                
                # 정답 텍스트 생성
                if isinstance(question_data['correct'], list):
                    correct_texts = [question_data['options'][idx] for idx in question_data['correct']]
                else:
                    correct_texts = [question_data['options'][question_data['correct']]]
                
                st.session_state.quiz_answers.append({
                    'question': question_data['question'],
                    'selected': selected_option,
                    'correct': correct_texts,
                    'is_correct': is_correct,
                    'explanation': question_data['explanation']
                })
                
                if is_correct:
                    st.session_state.quiz_score += 1
                    st.success(f"✅ 정답입니다! {question_data['explanation']}")
                else:
                    st.error(f"⚠️ 위험한 선택입니다! ❌ 오답입니다.")
                    st.warning(f"**경고**: 선택하신 행동은 위험할 수 있습니다. {question_data['explanation']}")
                    if len(correct_texts) > 1:
                        st.info("💡 올바른 답: " + ", ".join(correct_texts))
                    else:
                        st.info("💡 올바른 답: " + correct_texts[0])
                
                st.session_state.current_question += 1
                
                if st.session_state.current_question >= len(quiz_questions):
                    st.session_state.current_page = 'result'
                    st.rerun()
                else:
                    st.rerun()
    else:
        st.session_state.current_page = 'result'
        st.rerun()

def show_result_page():
    """결과 화면"""
    st.title("📊 분석 결과")
    st.markdown("---")
    
    # 대피 시나리오 표시
    if 'evacuation_scenario' in st.session_state:
        st.subheader("🚨 대피 시나리오")
        scenario = st.session_state.evacuation_scenario
        
        with st.expander("📋 생성된 대피 시나리오 보기", expanded=False):
            st.markdown(f"**{scenario['title']}**")
            st.markdown("---")
            for step_data in scenario['steps']:
                st.markdown(f"**단계 {step_data['step']}: {step_data['action']}**")
                st.markdown(f"{step_data['description']}")
                st.markdown("")
        
        st.markdown("---")
    
    # 위험도 점수 표시
    risk_score = st.session_state.risk_score
    st.subheader("위험도 분석")
    
    if risk_score >= 80:
        risk_level = "매우 위험"
        risk_color = "🔴"
    elif risk_score >= 60:
        risk_level = "위험"
        risk_color = "🟠"
    elif risk_score >= 40:
        risk_level = "주의"
        risk_color = "🟡"
    else:
        risk_level = "안전"
        risk_color = "🟢"
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("위험도 점수", f"{risk_score}점", delta=f"{risk_level} {risk_color}")
        st.progress(risk_score / 100)
    
    with col2:
        st.markdown(f"**건물 종류**: {st.session_state.building_type}")
        st.markdown(f"**화재 원인**: {st.session_state.fire_cause}")
        st.markdown(f"**건물 층수**: {st.session_state.floor}층")
        st.markdown(f"**화재 위치**: {st.session_state.fire_location}")
        st.markdown(f"**온도**: {st.session_state.temperature}°C")
        st.markdown(f"**바람세기**: {st.session_state.wind_speed}m/s")
    
    st.markdown("---")
    
    # 퀴즈 결과
    st.subheader("퀴즈 결과")
    quiz_score = st.session_state.quiz_score
    total_questions = st.session_state.total_questions
    score_percentage = (quiz_score / total_questions * 100) if total_questions > 0 else 0
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("정답 수", f"{quiz_score} / {total_questions}")
    with col2:
        st.metric("점수", f"{score_percentage:.1f}%")
    
    st.progress(score_percentage / 100)
    
    # 피드백
    st.markdown("---")
    st.subheader("📋 상세 피드백")
    
    for idx, answer in enumerate(st.session_state.quiz_answers, 1):
        with st.expander(f"문제 {idx}: {answer['question']}"):
            if answer['is_correct']:
                st.success(f"✅ 정답: {answer['selected']}")
            else:
                st.error(f"❌ 선택한 답: {answer['selected']}")
                if isinstance(answer['correct'], list):
                    st.info(f"✅ 정답: {', '.join(answer['correct'])}")
                else:
                    st.info(f"✅ 정답: {answer['correct']}")
            st.markdown(f"**설명**: {answer['explanation']}")
    
    # 화재 예방 팁
    st.markdown("---")
    st.subheader("💡 화재 예방 팁")
    tips = get_fire_prevention_tips(st.session_state.building_type, st.session_state.fire_cause)
    for tip in tips:
        st.info(f"• {tip}")
    
    st.markdown("---")
    
    # 버튼
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("📝 학습 리포트 보기", use_container_width=True, key="report_btn"):
            st.session_state.current_page = 'report'
            st.rerun()
    with col2:
        if st.button("🔄 다시 시작하기", use_container_width=True, key="restart_btn"):
            st.session_state.current_page = 'select'
            st.rerun()
    with col3:
        if st.button("🏠 메인으로", use_container_width=True, key="home_btn"):
            st.session_state.current_page = 'main'
            st.rerun()

def show_report_page():
    """학습 리포트 화면"""
    st.title("📚 학습 리포트")
    st.markdown("---")
    
    # 현재 세션 결과 분석
    quiz_score = st.session_state.quiz_score
    total_questions = st.session_state.total_questions
    score_percentage = (quiz_score / total_questions * 100) if total_questions > 0 else 0
    
    st.subheader("이번 시뮬레이션 결과")
    
    # 잘한점과 개선할점 분석
    good_points = []
    improvement_points = []
    
    # 잘한점 분석
    if score_percentage >= 80:
        good_points.append("높은 점수로 화재 대피 지식이 우수합니다.")
    if quiz_score > 0:
        correct_count = sum(1 for ans in st.session_state.quiz_answers if ans['is_correct'])
        if correct_count >= total_questions * 0.6:
            good_points.append("대부분의 문제에서 올바른 판단을 했습니다.")
    
    # 개선할점 분석
    if score_percentage < 60:
        improvement_points.append("화재 대피 지식을 더 학습할 필요가 있습니다.")
    
    wrong_answers = [ans for ans in st.session_state.quiz_answers if not ans['is_correct']]
    if len(wrong_answers) > 0:
        improvement_points.append(f"{len(wrong_answers)}개 문제에서 개선이 필요합니다.")
    
    # 기본값 설정 (최소 2개씩)
    if len(good_points) < 2:
        good_points.append("시뮬레이션을 완료했습니다.")
        good_points.append("화재 상황에 대한 관심을 보여주셨습니다.")
    
    if len(improvement_points) < 2:
        improvement_points.append("화재 예방 지식을 지속적으로 학습하세요.")
        improvement_points.append("정기적인 화재 대피 훈련에 참여하세요.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ✅ 잘한점 (2가지)")
        for i, point in enumerate(good_points[:2], 1):
            st.success(f"{i}. {point}")
    
    with col2:
        st.markdown("### 📈 개선할점 (2가지)")
        for i, point in enumerate(improvement_points[:2], 1):
            st.warning(f"{i}. {point}")
    
    # 기록 저장
    st.markdown("---")
    st.subheader("기록 저장")
    
    record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "building_type": st.session_state.building_type,
        "fire_cause": st.session_state.fire_cause,
        "risk_score": st.session_state.risk_score,
        "quiz_score": quiz_score,
        "total_questions": total_questions,
        "score_percentage": score_percentage,
        "good_points": good_points[:2],
        "improvement_points": improvement_points[:2]
    }
    
    if st.button("💾 이번 결과 저장하기", use_container_width=True, key="save_record_btn"):
        records = load_learning_records()
        records.append(record)
        save_learning_records(records)
        st.success("✅ 기록이 저장되었습니다!")
        st.session_state.learning_records = records
    
    # 누적 기록 보기
    st.markdown("---")
    st.subheader("📊 누적 학습 기록")
    
    records = load_learning_records()
    if records:
        # 최근 기록부터 표시
        records.reverse()
        
        for idx, rec in enumerate(records[:10], 1):  # 최근 10개만 표시
            with st.expander(f"기록 {idx}: {rec['date']} - 점수 {rec['score_percentage']:.1f}%"):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**건물**: " + rec['building_type'])
                    st.markdown("**화재 원인**: " + rec['fire_cause'])
                    st.markdown("**위험도**: " + str(rec['risk_score']) + "점")
                with col2:
                    st.markdown("**퀴즈 점수**: " + f"{rec['quiz_score']}/{rec['total_questions']}")
                    st.markdown("**점수율**: " + f"{rec['score_percentage']:.1f}%")
                
                st.markdown("**잘한점**:")
                for point in rec['good_points']:
                    st.success(f"• {point}")
                
                st.markdown("**개선할점**:")
                for point in rec['improvement_points']:
                    st.warning(f"• {point}")
    else:
        st.info("아직 저장된 기록이 없습니다. 시뮬레이션을 완료하고 기록을 저장해보세요!")
    
    st.markdown("---")
    
    # 버튼
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("🔄 다시 시작하기", use_container_width=True, key="restart_from_report_btn"):
            st.session_state.current_page = 'select'
            st.rerun()
    with col2:
        if st.button("📊 결과 보기", use_container_width=True, key="back_result_btn"):
            st.session_state.current_page = 'result'
            st.rerun()
    with col3:
        if st.button("🏠 메인으로", use_container_width=True, key="home_from_report_btn"):
            st.session_state.current_page = 'main'
            st.rerun()

# 메인 앱 로직
def main():
    try:
        current_page = st.session_state.current_page
        
        if current_page == 'main':
            show_main_page()
        elif current_page == 'select':
            show_select_page()
        elif current_page == 'scenario':
            show_scenario_page()
        elif current_page == 'quiz':
            show_quiz_page()
        elif current_page == 'result':
            show_result_page()
        elif current_page == 'report':
            show_report_page()
        else:
            show_main_page()
    
    except Exception as e:
        st.error(f"❌ 계산에 문제가 생겼습니다: {str(e)}")
        st.info("다시 시도해주세요.")
        
        if st.button("🔄 다시 시도하기", key="retry_btn"):
            st.session_state.current_page = 'main'
            st.rerun()

if __name__ == "__main__":
    main()
