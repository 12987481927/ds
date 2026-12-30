"""챕터 02 - 자료형 확인
"""

나이 = 25 # int - 정수
키 = 173.5 # float - 실수
이름 = "철수" # str - 문자열
수강중 = True  # bool - 참 / 거짓

print(나이, type(나이).__name__)
print(키, type(키).__name__)
print(이름, type(이름).__name__)
print(수강중, type(수강중).__name__)
print()
print("25 + 1     =", 나이 + 1)             # 정수의 덧셈
print("'25' + '1' =", "25" + "1")           # 문자열의 연결

print()
print("[버림과 반올림]")
print("int(3.9) =", int(3.9)) # int()는 소수 부분을 버린다.
print("int(3.1) =", int(3.1))
print("int(-3.9) = ", int(-3.9))
print("round(3.9) = ", round(3.9)) # round는 짝수 반올림이다.
print("rount(3.5) = ", round(3.5))
print("round(2.5) = ", round(2.5))