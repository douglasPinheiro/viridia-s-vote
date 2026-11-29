# ============================================================
# FASE 04 — O COFRE DOS ESTADOS
# Introdução + conclusão narrativa
# ============================================================


# ------------------------------------------------------------
# INTRODUÇÃO
# ------------------------------------------------------------

label phase_04_intro:

    scene expression Transform(
        "images/backgrounds/cofre.png",
        size=(config.screen_width, config.screen_height)
    )
    with fade

    # 01 — Analista
    show protagonist serious at protagonist_left
    protagonist "O próximo registro está protegido por um sistema de validação estrutural. Não parece ser apenas uma questão de autenticação."

    # 02 — Augusto
    hide protagonist
    show augusto neutral at augusto_right
    augusto "Você é o analista enviado para acessar o cofre?"

    # 03 — Analista
    hide augusto
    show protagonist neutral at protagonist_left
    protagonist "Sim. Recebi autorização para recuperar o próximo conjunto de registros."

    # 04 — Augusto
    hide protagonist
    show augusto neutral at augusto_right
    augusto "Autorização não significa competência. O cofre está aberto para avaliação, não para acesso irrestrito."

    # 05 — Analista
    hide augusto
    show protagonist concerned at protagonist_left
    protagonist "O sistema exige que eu construa uma estrutura antes de liberar os dados?"

    # 06 — Augusto
    hide protagonist
    show augusto neutral at augusto_right
    augusto "Uma árvore de busca. Sete estados. Cada inserção altera a estrutura. E toda alteração precisa ser observada."

    # 07 — Augusto
    show augusto concerned at augusto_right
    augusto "Se você simplesmente inserir os valores sem considerar o resultado, poderá construir uma árvore que funcione... mas que se torne ineficiente."

    # 08 — Analista
    hide augusto
    show protagonist serious at protagonist_left
    protagonist "Então não basta manter os valores ordenados. A estrutura também precisa permanecer equilibrada."

    # 09 — Augusto
    hide protagonist
    show augusto neutral at augusto_right
    augusto "Exatamente. Uma árvore AVL monitora o equilíbrio de seus nós. Quando a diferença entre as alturas ultrapassa o limite permitido, precisamos corrigir sua estrutura."

    # 10 — Analista
    hide augusto
    show protagonist neutral at protagonist_left
    protagonist "E as rotações permitem reorganizar os nós sem perder a propriedade da árvore de busca?"

    # 11 — Augusto
    hide protagonist
    show augusto neutral at augusto_right
    augusto "Agora está fazendo as perguntas certas. Observe cada comparação. Não escolha um lado por impulso."

    # 12 — Augusto
    show augusto happy at augusto_right
    augusto "Quando terminar, quero que encontre o estado 70. Não porque eu lhe diga onde ele está, mas porque você será capaz de seguir a estrutura."

    # 13 — Augusto
    show augusto neutral at augusto_right
    augusto "O cofre está pronto. Comece pela primeira chave. E não confunda velocidade com eficiência."

    hide augusto
    with dissolve

    # O screen deve retornar quando o puzzle estiver concluído.
    call screen phase04_challenge
    
    jump phase_04_complete


# ------------------------------------------------------------
# CONCLUSÃO
# ------------------------------------------------------------

label phase_04_complete:

    scene expression Transform(
        "images/backgrounds/cofre.png",
        size=(config.screen_width, config.screen_height)
    )

    $ phase_04_seal_recovered = True

    # 01 — Analista
    show protagonist happy at protagonist_left
    protagonist "Estado 70 localizado. A árvore permaneceu equilibrada durante todo o processo."

    # 02 — Augusto
    hide protagonist
    show augusto neutral at augusto_right
    augusto "Bom trabalho. Você entendeu que a estrutura é tão importante quanto os dados."

    # 03 — Analista
    hide augusto
    show protagonist concerned at protagonist_left
    protagonist "Mas esses registros parecem ter sido organizados para esconder alguma coisa."

    # 04 — Augusto
    hide protagonist
    show augusto concerned at augusto_right
    augusto "Também suspeito disso. Ainda não tenho provas."

    # 05 — Augusto
    show augusto neutral at augusto_right
    augusto "Continue investigando. E não confie apenas no que parece estar organizado."

    hide augusto
    hide protagonist
    with dissolve

    jump phase_05_intro