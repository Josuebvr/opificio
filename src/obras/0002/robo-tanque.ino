/*
  Robô Tanque
  ESP32 DOIT DevKit V1 + TB6612FNG + RemoteXY
  RemoteXY 4.1.10 ou posterior
*/

// ===== REMOTEXY: WI-FI =====
#define REMOTEXY_MODE__ESP32CORE_WIFI_POINT
#include <WiFi.h>
#define REMOTEXY_WIFI_SSID "RoboTanque"
#define REMOTEXY_WIFI_PASSWORD "********" // defina a sua senha
#define REMOTEXY_SERVER_PORT 6377
#include <RemoteXY.h>

// ===== INTERFACE REMOTEXY =====
#pragma pack(push, 1)
uint8_t const PROGMEM RemoteXY_CONF_PROGMEM[] = {
  255,2,0,0,0,50,0,19,0,0,0,82,111,98,111,32,84,97,110,113,
  117,101,0,31,2,106,200,200,84,1,1,2,0,4,14,50,7,86,26,13,
  14,57,32,2,26,4,81,52,7,86,157,13,14,57,32,2,26
};

struct {
  int8_t Motor_Esquerdo;  // -100 a 100
  int8_t Motor_Direito;   // -100 a 100
  uint8_t connect_flag;
} RemoteXY;
#pragma pack(pop)

// ===== PINOS DO TB6612FNG =====
// Motor esquerdo: canal A
const int PWMA = 25;
const int AIN1 = 26;
const int AIN2 = 27;
// Motor direito: canal B
const int PWMB = 14;
const int BIN1 = 32;
const int BIN2 = 33;
// Habilitação do driver
const int STBY = 13;
// PWM para Arduino-ESP32 3.x
const int PWM_FREQ = 1000;
const int PWM_RES = 8;

// ===== CONTROLE DE CADA MOTOR =====
void controlarMotor(int pwmPin, int in1, int in2, int comando) {
  // Zona morta para evitar movimentos com valores muito pequenos
  if (abs(comando) < 5) {
    ledcWrite(pwmPin, 0);
    digitalWrite(in1, LOW);
    digitalWrite(in2, LOW);
    return;
  }
  // Define o sentido de rotação
  if (comando > 0) {
    digitalWrite(in1, HIGH);
    digitalWrite(in2, LOW);
  } else {
    digitalWrite(in1, LOW);
    digitalWrite(in2, HIGH);
  }
  // Converte -100..100 em PWM de 0..255
  int velocidade = map(abs(comando), 0, 100, 0, 255);
  ledcWrite(pwmPin, velocidade);
}

void pararMotores() {
  ledcWrite(PWMA, 0);
  ledcWrite(PWMB, 0);
  digitalWrite(AIN1, LOW);
  digitalWrite(AIN2, LOW);
  digitalWrite(BIN1, LOW);
  digitalWrite(BIN2, LOW);
}

// ===== CONFIGURAÇÃO =====
void setup() {
  pinMode(AIN1, OUTPUT);
  pinMode(AIN2, OUTPUT);
  pinMode(BIN1, OUTPUT);
  pinMode(BIN2, OUTPUT);
  pinMode(STBY, OUTPUT);
  // Configura PWM nos GPIOs dos motores
  ledcAttach(PWMA, PWM_FREQ, PWM_RES);
  ledcAttach(PWMB, PWM_FREQ, PWM_RES);
  pararMotores();
  // Inicializa RemoteXY e a rede Wi-Fi
  RemoteXY_Init();
  // Mantém os motores desabilitados até inicializar
  digitalWrite(STBY, HIGH);
}

// ===== LOOP PRINCIPAL =====
void loop() {
  // Atualiza a comunicação com o aplicativo
  RemoteXYEngine.handler();
  // Atualiza os motores conforme os sliders
  controlarMotor(
    PWMA, AIN1, AIN2,
    RemoteXY.Motor_Esquerdo
  );
  controlarMotor(
    PWMB, BIN1, BIN2,
    RemoteXY.Motor_Direito
  );
}
