speaker 프로그램은 이 컴퓨터에 연결된 스피커로 오디오 파일을 재생합니다.

지원하는 오디오 파일 형식은 몇 가지뿐입니다.
* DFPWM: https://music.madefor.cc와 같은 외부 도구를 사용하여 음악을 DFPWM으로 변환할 수 있습니다.
* WAV: WAV 파일은 채널이 정확히 1개이고 샘플링 레이트가 48kHz인 8비트 PCM 또는 DFPWM이어야 합니다.

## 예:
* `speaker play example.dfpwm left`는 컴퓨터 왼쪽의 스피커를 사용하여 "example.dfpwm" 오디오 파일을 재생합니다.
* `speaker stop` 명령은 재생 중인 모든 오디오를 멈춥니다.
