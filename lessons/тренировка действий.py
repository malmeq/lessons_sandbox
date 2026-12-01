
import Arma_project.arm as Arm

Human1 = Arm.Human("Tolik", 25)
Human2 = Arm.Human("Ebolik", 30)
Human3 = Arm.Human("Kolyasik", 40)

Rota1 = Arm.Rota([Human1, Human2])

Polk1 = Arm.Polk()
Polk1.add_rota(Rota1)


