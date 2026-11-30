
# Singleton Pattern 실습

## 1. 실습 정보
- 언어: Python
- 실행 환경: Python 3.14.0
- 주제: Singleton Pattern 구현

## 2. 실행 방법

터미널에서 다음 명령어를 입력합니다.

```bash
python main.py
```

## 3. 실행 결과

```text
obj1과 obj2는 같은 객체인가? True
obj1의 count: 10
obj2의 count: 10
```

## 4. 구현 설명

Singleton 패턴은 클래스의 인스턴스가 하나만 생성되도록 제한하는 디자인 패턴이다.

본 코드에서는 클래스 변수인 _instance에 생성된 인스턴스를 저장한다.
__new__() 메서드에서 기존 인스턴스가 있는지 확인하고,
이미 생성된 경우 새로운 객체를 만들지 않고 기존 객체를 반환한다.

따라서 obj1과 obj2는 동일한 인스턴스를 참조한다.
obj1에서 count 값을 10으로 변경하면 obj2에서도 동일한 값이 확인되므로 상태가 공유됨을 알 수 있다.
