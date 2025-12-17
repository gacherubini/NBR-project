def montar_orcamento(qiii):
    itens = []

    # 1. TERRENO
    itens.append({
        "item": "1.1",
        "descricao": "Terreno",
        "quantidade": qiii["area_terreno"],
        "unidade": "m²",
        "valor_unitario": qiii["valor_m2_terreno"],
        "valor_total": qiii["custo_terreno"]
    })

    # 2. PROJETOS
    projetos_map = [
        ("2.1", "Projeto Arquitetônico", "arquitetonico"),
        ("2.2", "Projeto Estrutural", "estrutural"),
        ("2.3", "Projeto de Instalações", "instalacoes"),
        ("2.4", "Projetos Interiores", "interiores"),
        ("2.5", "Compatibilização de projetos", "compatibilizacao"),
        ("2.6", "Projeto arquitetônico executivo", "executivo"),
        ("2.7", "Documentação incorporação", "incorporacao"),
        ("2.8", "Marketing", "marketing")
    ]

    for item, desc, key in projetos_map:
        if key in qiii["projetos"]:
            valor = qiii["projetos"][key]
            itens.append({
                "item": item,
                "descricao": desc,
                "quantidade": 1,
                "unidade": "verba",
                "valor_unitario": valor,
                "valor_total": valor
            })

    # 3. EXECUÇÃO DA OBRA
    execucao_map = [
        ("3.1", "Fundações", "fundacoes"),
        ("3.2", "Construção Civil", "construcao_civil"),
        ("3.3", "Equipamentos e Instalações", "equipamentos"),
        ("3.4", "Obras e Serviços Complementares", "complementares"),
        ("3.5", "FF&E", "ffe")
    ]

    for item, desc, key in execucao_map:
        if key in qiii["execucao_obra"]:
            valor = qiii["execucao_obra"][key]
            itens.append({
                "item": item,
                "descricao": desc,
                "quantidade": 1,
                "unidade": "verba",
                "valor_unitario": valor,
                "valor_total": valor
            })

    total = sum(i["valor_total"] for i in itens)

    return {
        "orcamento": {
            "total": round(total, 2),
            "itens": itens
        }
    }
