from tasks import tasks
from agent import AgentePlanificador


def ejecutar():
    # Creamos el agente [cite: 12]
    agente = AgentePlanificador()

    # Obtenemos la planificación
    plan = agente.analizar_y_planificar(tasks)

    # Guardamos en el archivo obligatorio
    with open("plan_semanal.txt", "w", encoding="utf-8") as f:
        f.write(plan)

    print("Sistema Finalizado. Revisa 'plan_semanal.txt'.")


if __name__ == "__main__":
    ejecutar()