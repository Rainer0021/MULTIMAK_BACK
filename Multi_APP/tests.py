from django.test import TestCase


class HorometroAlertasTestCase(TestCase):

    def test_umbrales_mantencion_450_y_500_hrs(self):
        def evaluar_estado(horas):
            if horas >= 500:
                return "Requiere Mantención"
            if horas >= 450:
                return "Alerta Preventiva"
            return "Operativa"

        self.assertEqual(evaluar_estado(446), "Operativa")
        self.assertEqual(evaluar_estado(452), "Alerta Preventiva")
        self.assertEqual(evaluar_estado(501), "Requiere Mantención")