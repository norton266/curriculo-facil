
class EstadoCurriculo:

    def __init__(self):

        self.dados = {
            "nome": "",
            "email": "",
            "telefone": "",
            "cidade": "",
            "resumo": "",
            "linkedin": "",
            "github": "",
            "experiencias": [],
            "formacoes": [],
            "certificacoes": [],
            "habilidades": [],
            "idiomas": []
        }

        # Guarda as etapas que o usuário confirmou,
        # inclusive quando não possui informações para uma delas.
        self.etapas_confirmadas = set()

    def atualizar(self, novos_dados):

        for campo, valor in novos_dados.items():

            if campo not in self.dados:
                continue

            if valor is not None and valor != "":
                self.dados[campo] = valor

    def obter(self):

        return self.dados

    
    def etapas_concluidas(self):

        dados = self.obter()

        etapas = []

        # Dados pessoais
        if (
            dados.get("nome")
            and (
                dados.get("email")
                or dados.get("telefone")
            )
        ):
            etapas.append("dados_pessoais")

        # Resumo profissional
        if dados.get("resumo"):
            etapas.append("resumo")

        # Experiências
        if dados.get("experiencias"):
            etapas.append("experiencias")

        # Formação acadêmica
        if dados.get("formacoes"):
            etapas.append("formacoes")

        # Certificações
        if dados.get("certificacoes"):
            etapas.append("certificacoes")

        # Habilidades
        if dados.get("habilidades"):
            etapas.append("habilidades")

        # Idiomas
        if dados.get("idiomas"):
            etapas.append("idiomas")

        return etapas


    def calcular_progresso(self):

        total_etapas = 7

        concluidas = self.etapas_concluidas()

        return round(
            (len(concluidas) / total_etapas) * 100
        )


        def marcar_etapa_concluida(self, etapa):

            etapas_validas = {
                "dados_pessoais",
                "experiencias",
                "formacoes",
                "certificacoes",
                "habilidades",
                "idiomas",
                "resumo"
            }

            if etapa in etapas_validas:
                self.etapas_confirmadas.add(etapa)

        def calcular_progresso(self):

            total_etapas = 7

            concluidas = self.etapas_concluidas()

            return round(
                (len(concluidas) / total_etapas) * 100
            )
