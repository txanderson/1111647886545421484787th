#!/usr/bin/env python3
"""
Gerador estático do site thalitamacedo.com.br.
Mantém todas as 16 páginas sincronizadas com layout, acessibilidade,
JSON-LD sem conflitos, breadcrumbs estruturados, linkagem interna e conteúdo único.

Uso (a partir da raiz do projeto):
    python _tools/build.py
"""
from pathlib import Path
import html
import json
import urllib.parse

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://thalitamacedo.com.br"
LASTMOD = "2026-12-17"

IMG_1X1 = f"{SITE}/img/thalita-1x1.jpg"
IMG_4X3 = f"{SITE}/img/thalita-4x3.jpg"
IMG_16X9 = f"{SITE}/img/thalita-16x9.jpg"
IMG_OG = f"{SITE}/img/og-thalita.jpg"
IMG_LIST = [IMG_1X1, IMG_4X3, IMG_16X9]

KNOWS_ABOUT = [
    "Terapia de casal",
    "Psicóloga de casal",
    "Psicólogo de casal",
    "Terapeuta de casais",
    "Terapia de casal online",
    "Psicoterapia individual",
    "Terapia Cognitivo-Comportamental",
    "Ansiedade",
    "Depressão",
    "Autoestima",
    "Transtornos alimentares",
    "Relacionamentos",
]

PHONE_SP = {
    "raw": "5511915628953",
    "schema": "+55-11-91562-8953",
    "display": "(11) 91562-8953",
}

PHONE_BA = {
    "raw": "5577999193730",
    "schema": "+55-77-99919-3730",
    "display": "(77) 99919-3730",
}

ADDR_SP = {
    "@type": "PostalAddress",
    "streetAddress": "Av. Brig. Faria Lima, 3477",
    "addressLocality": "São Paulo",
    "addressRegion": "SP",
    "postalCode": "04538-133",
    "addressCountry": "BR",
}
GEO_SP = {"@type": "GeoCoordinates", "latitude": -23.5866, "longitude": -46.6819}

ADDR_BA = {
    "@type": "PostalAddress",
    "streetAddress": "Av. Otávio Santos, 227 – Recreio",
    "addressLocality": "Vitória da Conquista",
    "addressRegion": "BA",
    "addressCountry": "BR",
}
GEO_BA = {"@type": "GeoCoordinates", "latitude": -14.8615, "longitude": -40.8442}

AREA_SERVED_ALL = [
    {
        "@type": "AdministrativeArea",
        "name": "Estado de São Paulo",
        "containedInPlace": {"@type": "Country", "name": "Brasil"},
    },
    {
        "@type": "AdministrativeArea",
        "name": "Bahia",
        "containedInPlace": {"@type": "Country", "name": "Brasil"},
    },
    {"@type": "Country", "name": "Brasil"},
]

AREA_SERVED_SP = [
    {
        "@type": "City",
        "name": "São Paulo",
        "geo": {"@type": "GeoCoordinates", "latitude": -23.5505, "longitude": -46.6333},
        "containedInPlace": {"@type": "AdministrativeArea", "name": "Estado de São Paulo"},
    },
    {
        "@type": "AdministrativeArea",
        "name": "Estado de São Paulo",
        "containedInPlace": {"@type": "Country", "name": "Brasil"},
    },
    {"@type": "Country", "name": "Brasil"},
]

AREA_SERVED_BA = [
    {
        "@type": "City",
        "name": "Vitória da Conquista",
        "geo": GEO_BA,
        "containedInPlace": {"@type": "AdministrativeArea", "name": "Bahia"},
    },
    {
        "@type": "AdministrativeArea",
        "name": "Bahia",
        "containedInPlace": {"@type": "Country", "name": "Brasil"},
    },
    {"@type": "Country", "name": "Brasil"},
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def wa_url(phone_raw: str, msg: str) -> str:
    encoded = urllib.parse.quote_plus(msg)
    return f"https://api.whatsapp.com/send?phone={phone_raw}&amp;text={encoded}"


def sp_neighborhood(slug: str, name: str, lat: float, lon: float, prep: str, copy_p1: str, copy_p2: str, faq_q: str, faq_a: str, unit_note: str, nearby: list):
    return {
        "path": f"terapia-de-casal/{slug}/index.html",
        "url": f"{SITE}/terapia-de-casal/{slug}/",
        "nav_label": name,
        "title": f"Terapia de Casal {prep} {name} | Psicóloga de Casal",
        "og_title": f"Terapia de Casal {prep} {name} | Psicóloga de Casal Thalita Macedo",
        "description": f"Terapia de casal {prep} {name} (SP) com a psicóloga de casal Thalita Macedo (CRP 03/22065). Atendimento online e presencial baseado na TCC.",
        "phone": PHONE_SP,
        "wa_msg": f"Olá, Thalita. Gostaria de saber mais sobre a terapia de casal ({name} - SP), por favor.",
        "unit": "sp",
        "area_served": [
            {
                "@type": "AdministrativeArea",
                "name": name,
                "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon},
                "containedInPlace": {
                    "@type": "City",
                    "name": "São Paulo",
                    "containedInPlace": {"@type": "AdministrativeArea", "name": "Estado de São Paulo"},
                },
            },
            {
                "@type": "AdministrativeArea",
                "name": "Estado de São Paulo",
                "containedInPlace": {"@type": "Country", "name": "Brasil"},
            },
            {"@type": "Country", "name": "Brasil"},
        ],
        "breadcrumb": [
            ("Início", "/"),
            ("Terapia de Casal", "/terapia-de-casal/"),
            (name, f"/terapia-de-casal/{slug}/"),
        ],
        "hero_h1": f'<span class="hero__title-l1">Terapia de casal {prep}<br class="br-m"> {name}</span><br class="br-wide"> com psicóloga de casal<br class="br-m"> e acolhimento.',
        "hero_lead1": f"Sou Thalita Macedo, <strong>psicóloga de casal</strong> atendendo casais {prep} {name} e de toda São Paulo.",
        "hero_lead2": "Com base na Terapia Cognitivo-Comportamental (TCC), trabalhamos padrões de comunicação, confiança e alinhamento emocional no ritmo da rotina do casal.",
        "regional": {
            "eyebrow": f"{name} · São Paulo",
            "title": f"Psicóloga de casal para quem está {prep} {name}",
            "paragraphs": [copy_p1, copy_p2],
            "meta_title": "Detalhes do atendimento",
            "bullets": [
                unit_note,
                "Modalidade online ou presencial (mediante disponibilidade de agenda)",
                "Sessões de 50 minutos, semanais ou a cada dez dias",
                "Agendamento direto pelo WhatsApp (11) 91562-8953",
            ],
            "nearby": nearby,
        },
        "extra_faq": (faq_q, faq_a),
    }


PAGES = [
    {
        "path": "index.html",
        "url": f"{SITE}/",
        "nav_label": "Início",
        "is_home": True,
        "title": "Psicóloga de Casal e Terapia de Casal | Thalita Macedo",
        "og_title": "Psicóloga de Casal e Terapia de Casal | Thalita Macedo",
        "description": "Psicóloga de casal e terapeuta de casais (CRP 03/22065). Terapia de casal e individual baseada na TCC, online e presencial em São Paulo e Vitória da Conquista.",
        "phone": PHONE_SP,
        "wa_msg": "Olá, Thalita. Eu gostaria de saber mais sobre a terapia, por favor.",
        "unit": "main",
        "area_served": AREA_SERVED_ALL,
        "breadcrumb": None,
        "hero_h1": '<span class="hero__title-l1">Terapia de casal e<br class="br-m"> individual</span><br class="br-wide"> para uma vida que vale a<br class="br-m"> pena ser vivida.',
        "hero_lead1": "Sou Thalita Macedo, <strong>psicóloga de casal</strong> e psicóloga clínica com mais de 6 anos de experiência.",
        "hero_lead2": "Juntos, vamos explorar suas experiências, compreender os padrões que influenciam sua vida e seu relacionamento, e construir caminhos para o bem-estar emocional.",
        "regional": None,
        "extra_faq": (
            "Quando procurar uma psicóloga ou psicólogo de casal?",
            "O acompanhamento com uma psicóloga ou psicólogo de casal é indicado sempre que o relacionamento enfrenta conflitos repetitivos, afastamento emocional, dificuldade de comunicação, quebra de confiança ou dúvidas sobre o futuro a dois — mas também ajuda de forma preventiva, antes que os desgastes se acumulem.",
        ),
    },
    {
        "path": "terapia-de-casal/index.html",
        "url": f"{SITE}/terapia-de-casal/",
        "nav_label": "Terapia de Casal",
        "is_pillar": True,
        "title": "Terapia de Casal: Psicóloga de Casal | Thalita Macedo",
        "og_title": "Terapia de Casal com Psicóloga de Casal | Thalita Macedo",
        "description": "Procurando terapia de casal, psicóloga de casal ou psicólogo de casal? Atendimento baseado na TCC com Thalita Macedo (CRP 03/22065), online e presencial.",
        "phone": PHONE_SP,
        "wa_msg": "Olá, Thalita. Gostaria de saber mais sobre a terapia de casal, por favor.",
        "unit": "main",
        "area_served": AREA_SERVED_ALL,
        "breadcrumb": [
            ("Início", "/"),
            ("Terapia de Casal", "/terapia-de-casal/"),
        ],
        "hero_h1": '<span class="hero__title-l1">Terapia de casal com<br class="br-m"> psicóloga</span><br class="br-wide"> para reconstruir o diálogo<br class="br-m"> e fortalecer o vínculo.',
        "hero_lead1": "Atendimento com <strong>psicóloga de casal</strong> baseado na Terapia Cognitivo-Comportamental (TCC), online e presencial.",
        "hero_lead2": "Um espaço ético, neutro e estruturado para que o casal compreenda ciclos de conflito, recupere a escuta mútua e tome decisões conscientes sobre a relação.",
        "regional": {
            "eyebrow": "Especialidade",
            "title": "Como a Terapia de Casal na TCC ajuda o relacionamento",
            "paragraphs": [
                "Muitas pessoas que pesquisam por um psicólogo de casal ou psicóloga de casal temem entrar em um ambiente de julgamento. Na prática clínica, a terapia de casal não serve para apontar culpados, mas para identificar os padrões de pensamento, fala e reação que mantêm o relacionamento preso em desgastes repetitivos, garantindo espaço igual de escuta aos dois parceiros.",
                "O acompanhamento é indicado tanto para momentos de crise aguda — como traição, quebra de confiança, afastamento afetivo ou dúvidas sobre a separação — quanto para casais que desejam alinhar projetos de vida, melhorar a intimidade e prevenir o acúmulo de mágoas.",
            ],
            "meta_title": "Formato da terapia de casal",
            "bullets": [
                "Abordagem estruturada na Terapia Cognitivo-Comportamental",
                "Sessões em dupla com duração de 50 minutos",
                "Frequência semanal ou a cada dez dias",
                "Atendimento online para todo o Brasil e presencial (SP e Vitória da Conquista)",
            ],
        },
        "custom_faq": [
            (
                "Como funciona a primeira sessão de terapia de casal?",
                "Na primeira sessão, ouvimos a história do relacionamento, os principais motivos que trouxeram o casal até a terapia e o que cada pessoa espera construir. A partir disso, definimos juntos os objetivos e o ritmo das sessões.",
            ),
            (
                "O psicólogo de casal toma partido de um dos dois?",
                "Não. O papel do psicólogo de casal é manter uma postura ética, imparcial e acolhedora com os dois parceiros. O foco das sessões não é decidir quem tem razão, mas ajudar o casal a enxergar o ciclo de comunicação que gera sofrimento e construir novos acordos.",
            ),
            (
                "E se um dos parceiros resistir a fazer terapia de casal?",
                "É muito comum que uma das pessoas tome a iniciativa primeiro. Nessas situações, explicar que a terapia é um espaço seguro e sem julgamentos costuma ajudar — e também é possível iniciar um atendimento individual para ganhar clareza emocional antes de convidar o parceiro novamente.",
            ),
            (
                "A terapia de casal online funciona tão bem quanto a presencial?",
                "Sim. A terapia de casal online baseada na Terapia Cognitivo-Comportamental segue o mesmo rigor técnico e sigilo do atendimento presencial, permitindo que o casal participe da mesma sala ou de locais diferentes sem perder tempo com deslocamento.",
            ),
            (
                "A sessão ocorre apenas de forma semanal?",
                "A sessão ocorre semanalmente ou a cada dez dias. Quando o casal estiver em processo de alta terapêutica, poderá ser avaliada a possibilidade de espaçar os atendimentos para o formato quinzenal.",
            ),
            (
                "Atende através de plano de saúde?",
                "O atendimento psicológico é particular e não trabalhamos com planos de saúde. Para mais informações sobre valores e agendamentos, entre em contato pelo WhatsApp.",
            ),
        ],
        "extra_faq": None,
    },
    {
        "path": "terapia-de-casal/perto-de-mim/index.html",
        "url": f"{SITE}/terapia-de-casal/perto-de-mim/",
        "nav_label": "Perto de Mim",
        "title": "Psicóloga de Casal Perto de Mim | Terapia de Casal",
        "og_title": "Psicóloga de Casal Perto de Mim | Terapia de Casal – Thalita Macedo",
        "description": "Procurando psicólogo de casal ou psicóloga de casal perto de você? Terapia de casal online e presencial com Thalita Macedo (CRP 03/22065), baseada na TCC.",
        "phone": PHONE_SP,
        "wa_msg": "Olá, Thalita. Estou procurando terapia de casal e gostaria de consultar disponibilidade, por favor.",
        "unit": "main",
        "area_served": [{"@type": "Country", "name": "Brasil"}],
        "breadcrumb": [
            ("Início", "/"),
            ("Terapia de Casal", "/terapia-de-casal/"),
            ("Perto de Mim", "/terapia-de-casal/perto-de-mim/"),
        ],
        "hero_h1": '<span class="hero__title-l1">Psicóloga de casal<br class="br-m"> perto de você</span><br class="br-wide"> presencial ou online,<br class="br-m"> no ritmo da sua rotina.',
        "hero_lead1": "Procurando uma <strong>psicóloga de casal</strong> ou psicólogo de casal próximo, com atendimento presencial ou online?",
        "hero_lead2": "Ofereço terapia de casal baseada em evidências com opções presenciais (em São Paulo e Vitória da Conquista) e sessões online com o mesmo sigilo e acolhimento.",
        "regional": {
            "eyebrow": "Presencial e Online",
            "title": "Como escolher entre atendimento presencial e online",
            "paragraphs": [
                "Quando um casal pesquisa por um psicólogo de casal perto de casa ou do trabalho, o principal objetivo costuma ser encaixar a sessão na rotina sem transformar o deslocamento em mais uma fonte de estresse. Hoje, a terapia de casal online regulamentada pelo Conselho Federal de Psicologia permite que o casal participe da mesma sala ou até de locais diferentes, mantendo total privacidade.",
                "Para quem prefere o encontro presencial, há disponibilidade de consulta na região do Itaim Bibi / Faria Lima (São Paulo - SP) e no bairro Recreio (Vitória da Conquista - BA). A disponibilidade de horários e a modalidade ideal são confirmadas diretamente pelo WhatsApp.",
            ],
            "meta_title": "Onde e como funciona",
            "bullets": [
                "Online por videochamada segura para todo o Brasil",
                "Presencial em São Paulo (região Itaim Bibi / Faria Lima)",
                "Presencial em Vitória da Conquista - BA (bairro Recreio)",
                "Confirmação rápida de horários e valores pelo WhatsApp",
            ],
            "nearby": [
                ("São Paulo", "/terapia-de-casal/sao-paulo/"),
                ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/"),
                ("Vitória da Conquista", "/terapia-de-casal/vitoria-da-conquista/"),
            ],
        },
        "extra_faq": (
            "A terapia de casal online tem a mesma eficácia da presencial?",
            "Sim. A psicoterapia online baseada na Terapia Cognitivo-Comportamental segue o mesmo rigor técnico, ético e sigiloso do atendimento presencial, facilitando a constância das sessões mesmo quando o casal tem agendas apertadas.",
        ),
    },
    {
        "path": "terapia-de-casal/sao-paulo/index.html",
        "url": f"{SITE}/terapia-de-casal/sao-paulo/",
        "nav_label": "São Paulo",
        "title": "Terapia de Casal em São Paulo | Psicóloga de Casal",
        "og_title": "Terapia de Casal em São Paulo | Psicóloga de Casal Thalita Macedo",
        "description": "Terapia de casal em São Paulo com a psicóloga de casal Thalita Macedo (CRP 03/22065). Atendimento online e presencial na região da Faria Lima / Itaim Bibi.",
        "phone": PHONE_SP,
        "wa_msg": "Olá, Thalita. Gostaria de saber mais sobre a terapia de casal em São Paulo, por favor.",
        "unit": "sp",
        "area_served": AREA_SERVED_SP,
        "breadcrumb": [
            ("Início", "/"),
            ("Terapia de Casal", "/terapia-de-casal/"),
            ("São Paulo", "/terapia-de-casal/sao-paulo/"),
        ],
        "hero_h1": '<span class="hero__title-l1">Terapia de casal em<br class="br-m"> São Paulo</span><br class="br-wide"> com psicóloga de casal<br class="br-m"> para fortalecer o diálogo.',
        "hero_lead1": "Atendimento com <strong>psicóloga de casal em São Paulo</strong>, baseado na Terapia Cognitivo-Comportamental (TCC).",
        "hero_lead2": "Sessões pensadas para a realidade de casais paulistanos que buscam clareza emocional, redução de conflitos e mais conexão no dia a dia.",
        "regional": {
            "eyebrow": "São Paulo · SP",
            "title": "Psicóloga de casal na capital paulista",
            "paragraphs": [
                "O ritmo acelerado de São Paulo, as longas jornadas de trabalho e o tempo no trânsito costumam reduzir os espaços de conversa tranquila dentro de casa. Muitos casais procuram um psicólogo de casal percebendo que passaram a conversar apenas sobre tarefas e pendências, deixando o afeto e a escuta em segundo plano.",
                "O acompanhamento pode ser feito de forma online — evitando deslocamentos pela cidade — ou presencialmente mediante agendamento na região da Av. Brigadeiro Faria Lima (Itaim Bibi), com fácil acesso a partir das zonas Oeste, Sul e Central.",
            ],
            "meta_title": "Atendimento em São Paulo",
            "bullets": [
                "Referência presencial: Av. Brig. Faria Lima, 3477 (Itaim Bibi)",
                "Opção online para qualquer bairro de São Paulo e Grande SP",
                "Sessões de 50 minutos, semanais ou a cada dez dias",
                "WhatsApp São Paulo: (11) 91562-8953",
            ],
            "nearby": [
                ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/"),
                ("Faria Lima", "/terapia-de-casal/faria-lima/"),
                ("Pinheiros", "/terapia-de-casal/pinheiros/"),
                ("Moema", "/terapia-de-casal/moema/"),
                ("Jardim Paulista", "/terapia-de-casal/jardim-paulista/"),
            ],
        },
        "extra_faq": (
            "Em qual região de São Paulo acontecem os atendimentos presenciais?",
            "Os atendimentos presenciais em São Paulo têm referência na região do Itaim Bibi / Av. Brigadeiro Faria Lima, 3477, mediante disponibilidade de agenda. Também realizo atendimento online para casais de toda a capital.",
        ),
    },
    sp_neighborhood(
        slug="itaim-bibi",
        name="Itaim Bibi",
        lat=-23.5856,
        lon=-46.6788,
        prep="no",
        copy_p1="Para casais que moram ou trabalham no Itaim Bibi, o atendimento oferece praticidade com referência presencial na Av. Brigadeiro Faria Lima, 3477, além da alternativa online para dias de agenda intensa ou viagens a trabalho.",
        copy_p2="As sessões seguem a Terapia Cognitivo-Comportamental (TCC), ajudando o casal a identificar gatilhos de discussão, reorganizar acordos cotidianos e resgatar a parceria emocional em um ambiente sigiloso.",
        faq_q="Há atendimento presencial no Itaim Bibi?",
        faq_a="Sim, há opção presencial na Av. Brigadeiro Faria Lima, 3477 (Itaim Bibi), sujeita à disponibilidade de horários, além da modalidade online.",
        unit_note="Referência presencial no bairro: Av. Brig. Faria Lima, 3477",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Faria Lima", "/terapia-de-casal/faria-lima/"), ("Vila Olímpia", "/terapia-de-casal/vila-olimpia/"), ("Vila Nova Conceição", "/terapia-de-casal/vila-nova-conceicao/")],
    ),
    sp_neighborhood(
        slug="faria-lima",
        name="Faria Lima",
        lat=-23.575,
        lon=-46.689,
        prep="na",
        copy_p1="Quem tem rotina ligada ao eixo da Faria Lima frequentemente enfrenta pressão profissional alta e pouco tempo livre em comum com o parceiro. Esse cansaço acumulado facilmente se reflete em impaciência, distanciamento e conversas interrompidas.",
        copy_p2="Com ponto de referência na própria Av. Brigadeiro Faria Lima, 3477, e opção de atendimento online, o processo terapêutico oferece estrutura objetiva para alinhar expectativas, comunicação e qualidade de convivência.",
        faq_q="É possível conciliar as sessões com a rotina de trabalho na Faria Lima?",
        faq_a="Sim. Trabalhamos com horários combinados previamente e possibilidade de formato online ou presencial na região da Av. Brig. Faria Lima, 3477, conforme disponibilidade.",
        unit_note="Referência na própria avenida: Av. Brig. Faria Lima, 3477",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/"), ("Pinheiros", "/terapia-de-casal/pinheiros/"), ("Jardim Paulista", "/terapia-de-casal/jardim-paulista/")],
    ),
    sp_neighborhood(
        slug="pinheiros",
        name="Pinheiros",
        lat=-23.567,
        lon=-46.693,
        prep="em",
        copy_p1="Casais que vivem ou circulam por Pinheiros contam com fácil acesso à região da Faria Lima / Itaim Bibi para sessões presenciais, além da flexibilidade da terapia online para manter a regularidade mesmo em semanas corridas.",
        copy_p2="Na terapia de casal baseada em evidências, transformamos discussões repetitivas em conversas produtivas, fortalecendo a empatia, a transparência financeira ou familiar e a intimidade do casal.",
        faq_q="Como funciona o deslocamento de Pinheiros até o atendimento presencial?",
        faq_a="A referência presencial na Av. Brig. Faria Lima, 3477 fica na continuação direta de Pinheiros, com acesso rápido pela própria avenida. Caso prefiram, o casal pode optar pelo atendimento online.",
        unit_note="Fácil acesso a partir de Pinheiros (eixo Av. Faria Lima)",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Faria Lima", "/terapia-de-casal/faria-lima/"), ("Vila Madalena", "/terapia-de-casal/vila-madalena/"), ("Jardim Paulista", "/terapia-de-casal/jardim-paulista/")],
    ),
    sp_neighborhood(
        slug="vila-madalena",
        name="Vila Madalena",
        lat=-23.555,
        lon=-46.691,
        prep="na",
        copy_p1="Para casais da Vila Madalena que buscam um espaço acolhedor e técnico para cuidar do relacionamento, o acompanhamento alia escuta sensível a ferramentas práticas da Terapia Cognitivo-Comportamental.",
        copy_p2="Vocês podem optar pelas sessões online, no conforto de casa, ou consultar a disponibilidade presencial na região vizinha do Itaim Bibi / Faria Lima, a poucos minutos da Vila Madalena.",
        faq_q="Podemos alternar ou escolher entre online e presencial morando na Vila Madalena?",
        faq_a="A modalidade ideal é alinhada diretamente no agendamento pelo WhatsApp, verificando a disponibilidade presencial na região da Faria Lima ou o formato online.",
        unit_note="Proximidade à zona oeste (Itaim Bibi / Faria Lima) e opção online",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Pinheiros", "/terapia-de-casal/pinheiros/"), ("Higienópolis", "/terapia-de-casal/higienopolis/"), ("Faria Lima", "/terapia-de-casal/faria-lima/")],
    ),
    sp_neighborhood(
        slug="vila-mariana",
        name="Vila Mariana",
        lat=-23.589,
        lon=-46.637,
        prep="na",
        copy_p1="Casais da Vila Mariana muitas vezes procuram terapia quando percebem que os mesmos desentendimentos voltam a acontecer, mesmo havendo carinho e vontade de permanecer juntos.",
        copy_p2="O atendimento oferece a praticidade das sessões online — sem depender do trânsito entre bairros — e também a possibilidade presencial na região do Itaim Bibi / Faria Lima, mediante disponibilidade de agenda.",
        faq_q="Morando na Vila Mariana, vale a pena fazer terapia de casal online?",
        faq_a="Para muitos casais da Vila Mariana, o formato online garante constância semanal sem gasto de tempo em deslocamento. Também é possível consultar horários presenciais na região da Faria Lima.",
        unit_note="Atendimento online prático e opção presencial no eixo Faria Lima",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Moema", "/terapia-de-casal/moema/"), ("Jardim Paulista", "/terapia-de-casal/jardim-paulista/"), ("Vila Nova Conceição", "/terapia-de-casal/vila-nova-conceicao/")],
    ),
    sp_neighborhood(
        slug="higienopolis",
        name="Higienópolis",
        lat=-23.544,
        lon=-46.658,
        prep="em",
        copy_p1="Para casais de Higienópolis que desejam reconstruir a confiança, melhorar a escuta ou atravessar transições importantes da vida a dois, a Terapia Cognitivo-Comportamental oferece direção clara sem julgamentos.",
        copy_p2="As sessões podem ser realizadas online, com total discrição e conforto, ou de forma presencial mediante agenda na região da Av. Brigadeiro Faria Lima.",
        faq_q="Como agendar terapia de casal para quem mora em Higienópolis?",
        faq_a="O agendamento é feito diretamente pelo WhatsApp (11) 91562-8953, onde verificamos o melhor horário e definimos a modalidade online ou presencial.",
        unit_note="Atendimento online reservado e referência presencial na Faria Lima",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Jardim Paulista", "/terapia-de-casal/jardim-paulista/"), ("Vila Madalena", "/terapia-de-casal/vila-madalena/"), ("Pinheiros", "/terapia-de-casal/pinheiros/")],
    ),
    sp_neighborhood(
        slug="jardim-paulista",
        name="Jardim Paulista",
        lat=-23.571,
        lon=-46.662,
        prep="no",
        copy_p1="Localizado ao lado do eixo Faria Lima / Itaim Bibi, o Jardim Paulista permite acesso rápido para quem prefere consultas presenciais, mantendo sempre a alternativa das sessões online quando o casal precisa de mais flexibilidade.",
        copy_p2="Trabalhamos questões como afastamento emocional, conflitos de comunicação, conciliação entre carreira e família, ciúmes e reconstrução de acordos conjugais.",
        faq_q="O atendimento fica próximo ao Jardim Paulista?",
        faq_a="Sim. A referência presencial na Av. Brig. Faria Lima, 3477 fica muito próxima ao Jardim Paulista, além da opção de atendimento online.",
        unit_note="Vizinho à referência presencial (Av. Brig. Faria Lima, 3477)",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/"), ("Faria Lima", "/terapia-de-casal/faria-lima/"), ("Higienópolis", "/terapia-de-casal/higienopolis/")],
    ),
    sp_neighborhood(
        slug="moema",
        name="Moema",
        lat=-23.601,
        lon=-46.665,
        prep="em",
        copy_p1="Casais de Moema encontram fácil deslocamento até a região do Itaim Bibi / Faria Lima para sessões presenciais, além da comodidade da terapia de casal online para encaixar o cuidado emocional na semana.",
        copy_p2="Durante o acompanhamento, o casal desenvolve habilidades concretas de regulação emocional, aprende a sair de ciclos de acusação e defensividade e constrói acordos mais leves para o dia a dia.",
        faq_q="Como funciona a terapia de casal para quem mora em Moema?",
        faq_a="As sessões têm 50 minutos, com frequência semanal ou a cada dez dias, podendo ser realizadas online ou presencialmente na região próxima do Itaim Bibi / Faria Lima, conforme agenda.",
        unit_note="Fácil acesso a partir de Moema (Itaim Bibi / Faria Lima) e online",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Vila Nova Conceição", "/terapia-de-casal/vila-nova-conceicao/"), ("Vila Mariana", "/terapia-de-casal/vila-mariana/"), ("Brooklin", "/terapia-de-casal/brooklin/")],
    ),
    sp_neighborhood(
        slug="vila-olimpia",
        name="Vila Olímpia",
        lat=-23.595,
        lon=-46.686,
        prep="na",
        copy_p1="A rotina corporativa intensa na Vila Olímpia muitas vezes drena a energia emocional do casal e deixa conversas importantes para depois. A terapia de casal cria um compromisso semanal protegido para cuidar da relação.",
        copy_p2="Com referência presencial ao lado da Vila Olímpia — na Av. Brigadeiro Faria Lima, 3477 — e opção online, fica simples manter a continuidade do processo terapêutico.",
        faq_q="Há atendimento próximo à Vila Olímpia?",
        faq_a="Sim. A região da Av. Brig. Faria Lima, 3477 (Itaim Bibi) faz divisa com a Vila Olímpia, oferecendo fácil acesso presencial, além da modalidade online.",
        unit_note="Ao lado da Vila Olímpia (Av. Brig. Faria Lima, 3477) e online",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/"), ("Brooklin", "/terapia-de-casal/brooklin/"), ("Vila Nova Conceição", "/terapia-de-casal/vila-nova-conceicao/")],
    ),
    sp_neighborhood(
        slug="vila-nova-conceicao",
        name="Vila Nova Conceição",
        lat=-23.586,
        lon=-46.668,
        prep="na",
        copy_p1="Para casais da Vila Nova Conceição, a proximidade com o Itaim Bibi / Faria Lima facilita o atendimento presencial em um ambiente reservado, somado à praticidade do atendimento online quando desejado.",
        copy_p2="A abordagem Cognitivo-Comportamental ajuda a trazer clareza para momentos de desgaste, mudanças familiares, questões de intimidade ou decisões importantes sobre o futuro da relação.",
        faq_q="O atendimento presencial fica perto da Vila Nova Conceição?",
        faq_a="Sim, a referência na Av. Brig. Faria Lima, 3477 fica imediatamente ao lado da Vila Nova Conceição. A disponibilidade presencial e online é confirmada pelo WhatsApp.",
        unit_note="Vizinho à Vila Nova Conceição (Av. Brig. Faria Lima, 3477) e online",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/"), ("Moema", "/terapia-de-casal/moema/"), ("Vila Olímpia", "/terapia-de-casal/vila-olimpia/")],
    ),
    sp_neighborhood(
        slug="brooklin",
        name="Brooklin",
        lat=-23.614,
        lon=-46.693,
        prep="no",
        copy_p1="Casais que moram ou trabalham no Brooklin podem contar com o atendimento online — ideal para otimizar o tempo entre expediente e casa — ou consultar disponibilidade presencial na região próxima da Faria Lima / Itaim Bibi.",
        copy_p2="As sessões auxiliam na resolução de conflitos recorrentes, no fortalecimento da confiança e na criação de uma comunicação mais clara, respeitosa e afetiva.",
        faq_q="Quem mora no Brooklin pode fazer terapia presencial ou online?",
        faq_a="Ambas as opções estão disponíveis conforme agenda: atendimento online por videochamada segura ou presencial na região próxima do Itaim Bibi / Faria Lima.",
        unit_note="Acesso rápido pelo eixo Berrini / Faria Lima e opção online",
        nearby=[("São Paulo", "/terapia-de-casal/sao-paulo/"), ("Vila Olímpia", "/terapia-de-casal/vila-olimpia/"), ("Moema", "/terapia-de-casal/moema/"), ("Itaim Bibi", "/terapia-de-casal/itaim-bibi/")],
    ),
    {
        "path": "terapia-de-casal/vitoria-da-conquista/index.html",
        "url": f"{SITE}/terapia-de-casal/vitoria-da-conquista/",
        "nav_label": "Vitória da Conquista",
        "title": "Terapia de Casal em Vitória da Conquista | Psicóloga de Casal",
        "og_title": "Terapia de Casal em Vitória da Conquista | Psicóloga de Casal Thalita Macedo",
        "description": "Terapia de casal em Vitória da Conquista (BA) com a psicóloga de casal Thalita Macedo (CRP 03/22065). Atendimento presencial no Recreio e online, baseado na TCC.",
        "phone": PHONE_BA,
        "wa_msg": "Olá, Thalita. Gostaria de saber mais sobre a terapia de casal em Vitória da Conquista, por favor.",
        "unit": "ba",
        "area_served": AREA_SERVED_BA,
        "breadcrumb": [
            ("Início", "/"),
            ("Terapia de Casal", "/terapia-de-casal/"),
            ("Vitória da Conquista", "/terapia-de-casal/vitoria-da-conquista/"),
        ],
        "hero_h1": '<span class="hero__title-l1">Terapia de casal em<br class="br-m"> Vitória da Conquista</span><br class="br-wide"> com psicóloga de casal<br class="br-m"> e escuta acolhedora.',
        "hero_lead1": "Sou Thalita Macedo, <strong>psicóloga de casal (CRP 03/22065)</strong> e psicóloga clínica em Vitória da Conquista, na Bahia.",
        "hero_lead2": "Atendimento presencial no bairro Recreio e online, baseado na Terapia Cognitivo-Comportamental (TCC), para fortalecer o diálogo, a confiança e o bem-estar do casal.",
        "regional": {
            "eyebrow": "Vitória da Conquista · Bahia",
            "title": "Atendimento presencial no Recreio e online na Bahia",
            "paragraphs": [
                "Em Vitória da Conquista, o atendimento presencial acontece na Av. Otávio Santos, 227 – Recreio, em um ambiente reservado e acolhedor pensado para oferecer conforto e sigilo ao casal.",
                "Para casais que procuram um psicólogo de casal na região ou residem em cidades vizinhas do sudoeste baiano, as sessões também podem ser realizadas online, mantendo a mesma estrutura clínica da Terapia Cognitivo-Comportamental.",
            ],
            "meta_title": "Unidade Vitória da Conquista",
            "bullets": [
                "Endereço: Av. Otávio Santos, 227 – Recreio, Vitória da Conquista – BA",
                "Atendimento presencial e online (consulte horários disponíveis)",
                "Sessões de 50 minutos, semanais ou a cada dez dias",
                "Agendamento pelo WhatsApp (77) 99919-3730",
            ],
            "nearby": [
                ("Perto de Mim (Online)", "/terapia-de-casal/perto-de-mim/"),
                ("São Paulo", "/terapia-de-casal/sao-paulo/"),
            ],
        },
        "extra_faq": (
            "Onde fica o consultório em Vitória da Conquista?",
            "O atendimento presencial em Vitória da Conquista fica na Av. Otávio Santos, 227 – Recreio. Para consultar horários disponíveis (presenciais ou online), basta chamar no WhatsApp (77) 99919-3730.",
        ),
    },
]


def get_faq_items(page: dict) -> list:
    if page.get("custom_faq"):
        return list(page["custom_faq"])
    items = [
        (
            "Como funciona o atendimento com Terapia Cognitivo-Comportamental?",
            "O atendimento com Terapia Cognitivo-Comportamental (TCC) funciona de forma estruturada e focada em objetivos específicos. Ela é uma abordagem baseada em evidências, muito utilizada para tratar questões de relacionamento, ansiedade, depressão, fobias, transtornos alimentares, entre outros.",
        ),
        (
            "Atende através de plano de saúde?",
            "O atendimento psicológico é particular e não trabalhamos com planos de saúde. Para mais informações sobre valores e agendamentos, entre em contato.",
        ),
        (
            "A sessão ocorre apenas de forma semanal?",
            "A sessão ocorre semanalmente ou a cada dez dias. Quando o paciente ou o casal estiver em processo de alta terapêutica, poderá ser avaliada a possibilidade de espaçar os atendimentos para o formato quinzenal.",
        ),
    ]
    if page.get("extra_faq"):
        items.insert(0, page["extra_faq"])
    return items


def build_jsonld(page: dict) -> str:
    webpage_id = f"{page['url']}#webpage"
    unit = page["unit"]

    # Entidade principal 100% consistente em TODAS as páginas (mesmo @id, mesmos atributos)
    negocio = {
        "@type": "ProfessionalService",
        "@id": f"{SITE}/#negocio",
        "name": "Thalita Macedo | Psicóloga de Casal",
        "alternateName": "Thalita Macedo | Terapia de Casal",
        "description": "Psicóloga de casal e terapeuta de casais (CRP 03/22065). Atendimento em terapia de casal e psicoterapia individual com abordagem cognitivo-comportamental.",
        "url": f"{SITE}/",
        "image": IMG_LIST,
        "logo": f"{SITE}/img/logo-cabecalho.png",
        "telephone": PHONE_SP["schema"],
        "areaServed": AREA_SERVED_ALL,
        "contactPoint": [
            {
                "@type": "ContactPoint",
                "telephone": PHONE_SP["schema"],
                "contactType": "agendamento",
                "areaServed": "BR-SP",
                "availableLanguage": "pt-BR",
            },
            {
                "@type": "ContactPoint",
                "telephone": PHONE_BA["schema"],
                "contactType": "agendamento",
                "areaServed": "BR-BA",
                "availableLanguage": "pt-BR",
            },
        ],
        "knowsAbout": KNOWS_ABOUT,
        "sameAs": ["https://www.instagram.com/thalitamacedopsi/"],
        "founder": {"@id": f"{SITE}/#thalita"},
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Serviços de Psicologia",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@id": f"{SITE}/#terapia-casal"}},
                {"@type": "Offer", "itemOffered": {"@id": f"{SITE}/#psicoterapia-individual"}},
            ],
        },
    }

    main_entity_id = f"{SITE}/#negocio"
    extra_nodes = []

    if unit == "sp":
        unit_id = f"{SITE}/#unidade-sao-paulo"
        main_entity_id = unit_id
        extra_nodes.append({
            "@type": "ProfessionalService",
            "@id": unit_id,
            "name": "Thalita Macedo | Psicóloga – São Paulo",
            "parentOrganization": {"@id": f"{SITE}/#negocio"},
            "url": f"{SITE}/terapia-de-casal/sao-paulo/",
            "image": IMG_LIST,
            "telephone": PHONE_SP["schema"],
            "address": ADDR_SP,
            "geo": GEO_SP,
            "areaServed": AREA_SERVED_SP,
        })
    elif unit == "ba":
        unit_id = f"{SITE}/#unidade-vitoria-da-conquista"
        main_entity_id = unit_id
        extra_nodes.append({
            "@type": "ProfessionalService",
            "@id": unit_id,
            "name": "Thalita Macedo | Psicóloga – Vitória da Conquista",
            "parentOrganization": {"@id": f"{SITE}/#negocio"},
            "url": f"{SITE}/terapia-de-casal/vitoria-da-conquista/",
            "image": IMG_LIST,
            "telephone": PHONE_BA["schema"],
            "address": ADDR_BA,
            "geo": GEO_BA,
            "areaServed": AREA_SERVED_BA,
        })

    webpage = {
        "@type": "WebPage",
        "@id": webpage_id,
        "url": page["url"],
        "name": page["title"],
        "description": page["description"],
        "isPartOf": {"@id": f"{SITE}/#website"},
        "about": {"@id": f"{SITE}/#thalita"},
        "mainEntity": {"@id": main_entity_id},
        "inLanguage": "pt-BR",
        "primaryImageOfPage": {
            "@type": "ImageObject",
            "url": IMG_1X1,
            "contentUrl": IMG_1X1,
            "width": 1200,
            "height": 1200,
            "caption": "Psicóloga Thalita Macedo, de blazer branco, sorrindo",
        },
        "image": IMG_LIST,
        "thumbnailUrl": IMG_1X1,
    }
    if not page.get("is_home") and page["area_served"]:
        webpage["spatialCoverage"] = page["area_served"][0]

    graph = [
        {
            "@type": "WebSite",
            "@id": f"{SITE}/#website",
            "url": f"{SITE}/",
            "name": "Thalita Macedo | Terapia de Casal",
            "description": "Psicóloga clínica e terapeuta de casais. Atendimento em terapia de casal e psicoterapia individual.",
            "inLanguage": "pt-BR",
            "publisher": {"@id": f"{SITE}/#negocio"},
        },
        webpage,
        negocio,
        *extra_nodes,
        {
            "@type": "Person",
            "@id": f"{SITE}/#thalita",
            "name": "Thalita Macedo",
            "jobTitle": "Psicóloga de casal e psicóloga clínica",
            "description": "Psicóloga de casal e psicóloga clínica com atuação em terapia de casal e Terapia Cognitivo-Comportamental.",
            "image": IMG_LIST,
            "url": f"{SITE}/",
            "mainEntityOfPage": {"@id": f"{SITE}/#webpage"},
            "identifier": {
                "@type": "PropertyValue",
                "propertyID": "CRP",
                "value": "03/22065",
            },
            "hasCredential": {
                "@type": "EducationalOccupationalCredential",
                "credentialCategory": "Registro profissional",
                "name": "CRP 03/22065",
                "recognizedBy": {
                    "@type": "Organization",
                    "name": "Conselho Regional de Psicologia da 3ª Região (CRP-03)",
                },
            },
            "knowsAbout": KNOWS_ABOUT,
            "sameAs": ["https://www.instagram.com/thalitamacedopsi/"],
            "worksFor": {"@id": f"{SITE}/#negocio"},
        },
        {
            "@type": "Service",
            "@id": f"{SITE}/#terapia-casal",
            "name": "Terapia de Casal",
            "serviceType": "Psicoterapia de casal",
            "description": "Atendimento psicológico para casais que desejam melhorar o diálogo, fortalecer a conexão e trabalhar dificuldades no relacionamento.",
            "provider": {"@id": f"{SITE}/#negocio"},
            "areaServed": AREA_SERVED_ALL,
        },
        {
            "@type": "Service",
            "@id": f"{SITE}/#psicoterapia-individual",
            "name": "Psicoterapia Individual",
            "serviceType": "Psicoterapia individual",
            "description": "Atendimento psicológico individual, com abordagem cognitivo-comportamental.",
            "provider": {"@id": f"{SITE}/#negocio"},
            "areaServed": {"@type": "Country", "name": "Brasil"},
        },
    ]

    if page["breadcrumb"]:
        bc_id = f"{page['url']}#breadcrumb"
        webpage["breadcrumb"] = {"@id": bc_id}
        graph.append({
            "@type": "BreadcrumbList",
            "@id": bc_id,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "name": label,
                    "item": f"{SITE}{href}",
                }
                for idx, (label, href) in enumerate(page["breadcrumb"], start=1)
            ],
        })

    faq_items = get_faq_items(page)
    if faq_items:
        graph.append({
            "@type": "FAQPage",
            "@id": f"{page['url']}#faq",
            "isPartOf": {"@id": webpage_id},
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": a,
                    },
                }
                for q, a in faq_items
            ],
        })

    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def render_regional(page: dict, wa_href: str) -> str:
    reg = page["regional"]
    if not reg:
        return ""
    paras = "\n".join(f"          <p>{esc(p)}</p>" for p in reg["paragraphs"])
    bullets = "\n".join(
        f'            <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>{esc(b)}</li>'
        for b in reg["bullets"]
    )
    nearby_html = ""
    if reg.get("nearby"):
        links = "\n".join(
            f'              <li><a href="{esc(href)}">{esc(label)}</a></li>'
            for label, href in reg["nearby"]
        )
        nearby_html = (
            '\n          <div class="regional__nearby">\n'
            '            <p class="regional__nearby-label">Outras regiões próximas</p>\n'
            '            <ul class="regional__nearby-list">\n'
            f"{links}\n"
            "            </ul>\n"
            "          </div>"
        )
    hub_link_html = ""
    if not page.get("is_pillar"):
        hub_link_html = '\n        <a class="regional__hub-link" href="/terapia-de-casal/">Ver guia completo de Terapia de Casal →</a>'
    return f"""
<!-- ============ CONTEXTO REGIONAL / SERVIÇO ============ -->
<section class="regional" id="atendimento-local" aria-labelledby="regional-titulo">
  <div class="container">
    <div class="regional__card">
      <div class="regional__body">
        <p class="eyebrow">{esc(reg["eyebrow"])}</p>
        <h2 id="regional-titulo" class="h2">{esc(reg["title"])}</h2>
{paras}{nearby_html}
      </div>
      <aside class="regional__meta">
        <h3 class="regional__meta-title">{esc(reg["meta_title"])}</h3>
        <ul class="checklist">
{bullets}
        </ul>
        <a class="btn btn--primary" href="{wa_href}" target="_blank" rel="noopener">Consultar Horários</a>{hub_link_html}
      </aside>
    </div>
  </div>
</section>
"""


def render_pillar_guide(page: dict) -> str:
    if not page.get("is_pillar"):
        return ""
    return """
<!-- ============ GUIA: COMO FUNCIONA A TERAPIA DE CASAL ============ -->
<section class="guide" id="guia-terapia-casal" aria-labelledby="guia-titulo">
  <div class="container">
    <header class="section-head">
      <p class="eyebrow">Passo a passo</p>
      <h2 id="guia-titulo" class="h2">Como funciona a terapia de casal na prática</h2>
      <p class="section-head__sub section-head__sub--plain">Entenda o papel da psicóloga de casal em cada etapa do acompanhamento.</p>
    </header>
    <div class="guide__grid">
      <article class="guide__card">
        <span class="guide__num" aria-hidden="true">1</span>
        <h3>Avaliação inicial do casal</h3>
        <p>Nas primeiras sessões, os dois parceiros têm espaço igual de escuta para relatar a história do relacionamento, os conflitos recorrentes e o que cada um espera construir.</p>
      </article>
      <article class="guide__card">
        <span class="guide__num" aria-hidden="true">2</span>
        <h3>Plano estruturado na TCC</h3>
        <p>Identificamos os gatilhos de discussão, crenças e padrões de comunicação que alimentam o desgaste, definindo objetivos claros e estratégias práticas para o dia a dia.</p>
      </article>
      <article class="guide__card">
        <span class="guide__num" aria-hidden="true">3</span>
        <h3>Novos acordos e autonomia</h3>
        <p>O casal desenvolve ferramentas de regulação emocional, escuta ativa e reconstrução da confiança para sustentar uma convivência mais leve — ou decidir o futuro com clareza.</p>
      </article>
    </div>
  </div>
</section>
"""


def render_pillar_locations(page: dict) -> str:
    if not page.get("is_pillar"):
        return ""
    sp_pages = [p for p in PAGES if p["unit"] == "sp"]
    other_pages = [p for p in PAGES if p["path"] in ("terapia-de-casal/vitoria-da-conquista/index.html", "terapia-de-casal/perto-de-mim/index.html")]
    sp_links = "\n".join(
        f'            <li><a href="{esc(p["url"].replace(SITE, ""))}">{esc(p["nav_label"])}</a></li>'
        for p in sp_pages
    )
    other_links = "\n".join(
        f'            <li><a href="{esc(p["url"].replace(SITE, ""))}">{esc(p["nav_label"])}</a></li>'
        for p in other_pages
    )
    return f"""
<!-- ============ REGIÕES ATENDIDAS (HUB LOCAL) ============ -->
<section class="locations" id="regioes" aria-labelledby="regioes-titulo">
  <div class="container">
    <div class="locations__card">
      <div>
        <p class="eyebrow">Presencial e Online</p>
        <h2 id="regioes-titulo" class="h2">Regiões de Atendimento</h2>
      </div>
      <div class="locations__groups">
        <div class="locations__group">
          <h3>São Paulo e Bairros</h3>
          <ul class="locations__list">
{sp_links}
          </ul>
        </div>
        <div class="locations__group">
          <h3>Bahia e Atendimento Online</h3>
          <ul class="locations__list">
{other_links}
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>
"""


def render_faq(page: dict) -> str:
    items = get_faq_items(page)
    html_items = []
    for idx, (q, a) in enumerate(items):
        open_attr = " open" if idx == 0 else ""
        html_items.append(
            f'      <details class="faq__item" name="faq"{open_attr}>\n'
            f'        <summary>{esc(q)}<svg class="icon" aria-hidden="true"><use href="#i-arrow-d"/></svg></summary>\n'
            f'        <div class="faq__answer"><p>{esc(a)}</p></div>\n'
            f'      </details>'
        )
    return "\n".join(html_items)


def render_nav_items(page: dict) -> str:
    if page.get("is_home"):
        items = [
            ("#inicio", "Início"),
            ("#sobre", "Sobre Mim"),
            ("#terapia", "Terapia"),
            ("#missao", "Missão"),
            ("#duvidas", "Dúvidas"),
        ]
    elif page.get("is_pillar"):
        items = [
            ("/", "Início"),
            ("#guia-terapia-casal", "Como Funciona"),
            ("#sobre", "Sobre Mim"),
            ("#atendimento", "Sessões"),
            ("#duvidas", "Dúvidas"),
        ]
    else:
        items = [
            ("/", "Início"),
            ("/terapia-de-casal/", "Terapia de Casal"),
            ("#sobre", "Sobre Mim"),
            ("#atendimento", "Sessões"),
            ("#duvidas", "Dúvidas"),
        ]
    return "\n".join(f'        <li><a href="{esc(href)}" data-nav>{esc(label)}</a></li>' for href, label in items)


def render_mission_section(page: dict) -> str:
    if not page.get("is_home"):
        return ""
    return """
<!-- ============ MISSÃO ============ -->
<section class="direct section" id="missao" aria-labelledby="direcionado-titulo">
  <div class="container">
    <header class="section-head">
      <h2 id="direcionado-titulo" class="h2">Missão</h2>
      <p class="section-head__sub">PROPÓSITO, VISÃO E VALORES</p>
    </header>

    <div class="carousel carousel--wide" data-carousel data-per="2" role="region" aria-roledescription="carrossel" aria-label="Missão e Instagram">
      <div class="carousel__viewport" tabindex="0">
        <div class="carousel__track">
          <article class="carousel__slide card card--icon" aria-roledescription="slide" aria-label="1 de 2">
            <span class="icon-arch" aria-hidden="true"><svg class="icon"><use href="#i-users"/></svg></span>
            <h3 class="card__title card__title--center">Missão</h3>
            <p>Oferecer atendimentos fundamentados na Terapia Cognitivo-Comportamental, com ética, responsabilidade e sigilo, garantindo um espaço seguro e acolhedor. Buscar constante atualização profissional para proporcionar um cuidado qualificado, auxiliando cada pessoa no autoconhecimento, desenvolvimento e fortalecimento emocional.</p>
            <ul class="checklist">
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Atendimento semanal ou a cada dez dias</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Individual ou em dupla</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>50 minutos por atendimento</li>
            </ul>
          </article>
          <article class="carousel__slide card card--icon" aria-roledescription="slide" aria-label="2 de 2">
            <span class="icon-arch" aria-hidden="true"><svg class="icon"><use href="#i-heart"/></svg></span>
            <h3 class="card__title card__title--center">Instagram</h3>
            <p>Meu Instagram é dedicado a casais, indivíduos e profissionais da psicologia que buscam ampliar seus conhecimentos e aprofundar a prática clínica, com conteúdos sobre autoconhecimento, desenvolvimento pessoal, abordagens terapêuticas e troca de experiências.</p>
            <p>Um espaço para compartilhar dicas, fortalecer relações e conectar pessoas interessadas na psicologia. Siga-me e enriqueça sua jornada pessoal e profissional com conteúdos relevantes!</p>
            <a class="btn btn--primary card__cta" href="https://www.instagram.com/thalitamacedopsi/" target="_blank" rel="noopener"><svg class="icon" aria-hidden="true"><use href="#i-ig"/></svg>Siga-me</a>
          </article>
        </div>
      </div>
      <div class="carousel__controls">
        <button class="carousel__btn" type="button" data-prev aria-label="Slide anterior"><svg class="icon" aria-hidden="true"><use href="#i-chev-l"/></svg></button>
        <div class="carousel__dots" role="group" aria-label="Escolher slide"></div>
        <button class="carousel__btn" type="button" data-next aria-label="Próximo slide"><svg class="icon" aria-hidden="true"><use href="#i-chev-r"/></svg></button>
      </div>
    </div>
  </div>
</section>
"""


def render_page(page: dict) -> str:
    is_home = bool(page.get("is_home"))
    prefix = "" if is_home else "/"
    logo_href = "#inicio" if is_home else "/"
    logo_aria = (
        "Thalita Macedo, psicóloga. Ir para o início"
        if is_home
        else "Thalita Macedo, psicóloga. Voltar para a página inicial"
    )
    footer_logo_aria = "Voltar ao início" if is_home else "Voltar para a página inicial"
    hero_more_href = "#terapia" if is_home else "#atendimento-local"
    phone = page["phone"]
    wa_href = wa_url(phone["raw"], page["wa_msg"])
    jsonld = build_jsonld(page)
    nav_items_html = render_nav_items(page)
    regional_html = render_regional(page, wa_href)
    pillar_guide_html = render_pillar_guide(page)
    mission_html = render_mission_section(page)
    pillar_locations_html = render_pillar_locations(page)
    faq_html = render_faq(page)
    casal_card_more = '\n            <a class="card__more" href="/terapia-de-casal/">Saiba mais sobre Terapia de Casal →</a>' if is_home else ""

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(page["title"])}</title>
  <meta name="description" content="{esc(page["description"])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#A85F3A">
  <link rel="canonical" href="{esc(page["url"])}">
  <link rel="icon" href="{prefix}img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{prefix}img/favicon.png">

  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:title" content="{esc(page["og_title"])}">
  <meta property="og:description" content="{esc(page["description"])}">
  <meta property="og:image" content="{IMG_OG}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Psicóloga Thalita Macedo, CRP 03/22065. Terapia de casal e individual.">
  <meta property="og:site_name" content="Thalita Macedo · Psicóloga">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(page["og_title"])}">
  <meta name="twitter:description" content="{esc(page["description"])}">
  <meta name="twitter:image" content="{IMG_OG}">
  <meta property="og:url" content="{esc(page["url"])}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Prata&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="{prefix}css/variables.css">
  <link rel="stylesheet" href="{prefix}css/base.css">
  <link rel="stylesheet" href="{prefix}css/components.css">
  <link rel="stylesheet" href="{prefix}css/sections.css">

  <script type="application/ld+json">
{jsonld}
  </script>
</head>
<body>

<!-- Ícones (sprite SVG) -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <defs>
    <symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-chev-l" viewBox="0 0 24 24"><path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-chev-r" viewBox="0 0 24 24"><path d="M9 18l6-6-6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-arrow-d" viewBox="0 0 24 24"><path d="M12 4v16M5 13l7 7 7-7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-up" viewBox="0 0 24 24"><path d="M18 15l-6-6-6 6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-menu" viewBox="0 0 24 24"><path d="M3 5.5h18M3 12h18M3 18.5h18" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></symbol>
    <symbol id="i-close" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></symbol>
    <symbol id="i-wa" viewBox="0 0 32 32"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M16 3.5C9.1 3.5 3.5 9.1 3.5 16c0 2.3.6 4.4 1.7 6.3L3.5 28.5l6.4-1.7c1.8 1 3.9 1.6 6.1 1.6 6.9 0 12.5-5.6 12.5-12.5S22.9 3.5 16 3.5z"/><path fill="currentColor" d="M12 9.8c-.3-.6-.6-.6-.9-.6h-.8c-.3 0-.7.1-1.1.5-.4.4-1.4 1.4-1.4 3.4s1.5 3.9 1.7 4.2c.2.3 2.9 4.6 7.2 6.3 3.5 1.4 4.3 1.1 5 1 .8-.1 2.5-1 2.8-2 .4-1 .4-1.8.2-2-.1-.2-.4-.3-.8-.5-.4-.2-2.5-1.2-2.9-1.4-.4-.1-.7-.2-1 .2-.3.4-1.1 1.4-1.3 1.7-.2.3-.5.3-.9.1-.4-.2-1.8-.7-3.4-2.1-1.3-1.1-2.1-2.5-2.4-2.9-.2-.4 0-.6.2-.8l.6-.7c.2-.2.3-.4.4-.7.1-.3.1-.5 0-.7-.1-.2-.9-2.3-1.3-3.1z"/></symbol>
    <symbol id="i-ig" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></symbol>
    <symbol id="i-users" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></g></symbol>
    <symbol id="i-heart" viewBox="0 0 24 24"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></symbol>
    <symbol id="i-usercheck" viewBox="0 0 24 24"><g fill="currentColor"><circle cx="9" cy="7.2" r="4.3"/><path d="M1.2 21.6v-1.1c0-3.9 3.2-7 7.1-7h1.4c3.9 0 7.1 3.1 7.1 7v1.1z"/></g><path d="M15.4 10.9l2.4 2.4 4.6-5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-monitor" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="3.5" width="19" height="13" rx="2"/><path d="M8 20.5h8M12 16.5v4"/></g></symbol>
    <symbol id="i-star" viewBox="0 0 24 24"><path d="M12 1.8l3 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.5l-6.3 3.7 1.5-7.1L1.8 9.2 9 8.4z" fill="currentColor"/></symbol>
    <symbol id="i-quote" viewBox="2 4.3 18 14.4"><path d="M7.2 5C4.3 5 2 7.3 2 10.2V18h7.8v-7.8H6c0-1.2 1-2.2 2.2-2.2V5zm10 0c-2.9 0-5.2 2.3-5.2 5.2V18h7.8v-7.8H16c0-1.2 1-2.2 2.2-2.2V5z" fill="currentColor"/></symbol>
  </defs>
</svg>

<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>

<!-- ============ CABEÇALHO ============ -->
<header class="site-header" id="inicio">
  <div class="site-header__bar container">
    <a class="site-header__logo" href="{logo_href}" aria-label="{logo_aria}">
      <img src="{prefix}img/logo-cabecalho.svg" width="799" height="156" alt="Thalita Macedo, Psicóloga CRP 03/22065">
    </a>

    <nav class="nav" id="menu" aria-label="Principal">
      <ul class="nav__list">
{nav_items_html}
      </ul>
    </nav>

    <a class="site-header__cta" href="{wa_href}" target="_blank" rel="noopener">Entrar em Contato</a>

    <button class="burger" type="button" aria-controls="menu" aria-expanded="false" aria-label="Abrir menu">
      <svg class="icon burger__open" aria-hidden="true"><use href="#i-menu"/></svg>
      <svg class="icon burger__close" aria-hidden="true"><use href="#i-close"/></svg>
    </button>
  </div>
</header>

<main id="conteudo">

<!-- ============ HERO ============ -->
<section class="hero" aria-labelledby="hero-titulo">
  <div class="hero__watermark" aria-hidden="true"><span>PSICOLOGIA</span><span>PSICOLOGIA</span></div>

  <div class="container">
    <div class="hero__grid">
      <div class="hero__text">
        <p class="hero__years reveal" style="--d:0ms">+ de 6 anos</p>
        <h1 id="hero-titulo" class="hero__title reveal" style="--d:80ms">{page["hero_h1"]}</h1>
        <p class="hero__lead reveal" style="--d:160ms">{page["hero_lead1"]}</p>
        <p class="hero__lead reveal" style="--d:220ms">{page["hero_lead2"]}</p>

        <div class="hero__bar reveal" style="--d:300ms">
          <ul class="hero__social" aria-label="Redes sociais">
            <li><a href="{wa_href}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg class="icon" aria-hidden="true"><use href="#i-wa"/></svg></a></li>
            <li><a href="https://www.instagram.com/thalitamacedopsi/" target="_blank" rel="noopener" aria-label="Instagram"><svg class="icon" aria-hidden="true"><use href="#i-ig"/></svg></a></li>
          </ul>
          <div class="hero__btns">
            <a class="hero-btn hero-btn--primary" href="{wa_href}" target="_blank" rel="noopener">Entrar em Contato</a>
            <a class="hero-btn hero-btn--light" href="{hero_more_href}">Saiba Mais</a>
          </div>
        </div>
      </div>

      <figure class="hero__photo reveal" style="--d:160ms">
        <img src="{prefix}img/hero.webp" width="1400" height="1489" fetchpriority="high" alt="Psicóloga Thalita Macedo, de blazer branco e braços cruzados, sorrindo">
        <figcaption class="hero__caption"><span>Psicóloga Thalita Macedo</span><strong>CRP 03/22065</strong></figcaption>
      </figure>
    </div>
  </div>
</section>
{regional_html}{pillar_guide_html}
<!-- ============ SOBRE MIM ============ -->
<section class="about" id="sobre" aria-labelledby="sobre-titulo">
  <div class="container about__head-wrap">
    <header class="section-head">
      <p class="eyebrow">CRP 03/22065</p>
      <h2 id="sobre-titulo" class="h2">Psicóloga Thalita Macedo</h2>
    </header>
  </div>

  <div class="about-wrap">
    <div class="container">
      <div class="about-card">
        <div class="about-card__text">
          <h3 class="about-card__label">Sobre Mim</h3>
          <p>Com mais de seis anos de experiência, atuo com dedicação na promoção de saúde emocional, guiada pelo compromisso com a psicologia.</p>
          <p>Ao longo da minha trajetória, tive o privilégio de caminhar ao lado de muitas pessoas, individualmente e em casal, em seus processos de autoconhecimento, superação e transformação, utilizando abordagens eficazes e alinhadas com cada realidade.</p>
          <p>Sinto-me realizada em ser uma presença de apoio, inspiração e esperança, ajudando meus pacientes a construírem uma vida mais leve, equilibrada e com propósito.</p>
          <a class="btn btn--primary" href="{wa_href}" target="_blank" rel="noopener">Entrar em Contato</a>
        </div>
        <figure class="about-card__photo">
          <img src="{prefix}img/sobre.webp" width="1100" height="1470" loading="lazy" alt="Thalita Macedo, de blazer escuro e braços cruzados, sorrindo">
        </figure>
        <div class="about-card__cred on-dark">
          <h3 class="about-card__cred-title">Graduação/Formação</h3>
          <ul class="credentials__list">
            <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Formada em psicologia em 2020</li>
            <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Especializanda em terapia de relacionamentos</li>
            <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Terapia Cognitivo-Comportamental</li>
            <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Psicologia Organizacional</li>
            <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Gestão pública</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ============ TERAPIA ============ -->
<section class="psico on-dark" id="terapia" aria-labelledby="psico-titulo">
  <div class="container psico__grid section">
    <div class="psico__intro">
      <p class="eyebrow eyebrow--light">Sobre a</p>
      <h2 id="psico-titulo" class="h2 h2--xl">Terapia</h2>
      <p>Através da terapia, vamos buscar um profundo autoconhecimento, compreendendo melhor emoções, pensamentos e comportamentos que influenciam sua vida e seus relacionamentos. Esse processo promove uma conexão mais saudável consigo mesmo e com o outro.</p>
      <p>Além disso, a terapia oferece ferramentas de regulação emocional, que ajudam a lidar com o estresse, a ansiedade e outros desafios, fortalecendo habilidades essenciais para construir relações mais equilibradas e uma vida mais satisfatória.</p>
    </div>

    <div class="carousel" data-carousel data-per="2" role="region" aria-roledescription="carrossel" aria-label="Transtornos e demandas atendidos">
      <div class="carousel__viewport" tabindex="0">
        <div class="carousel__track">
          <article class="carousel__slide card card--list" aria-roledescription="slide" aria-label="1 de 2">
            <h3 class="card__title">Terapia de Casal</h3>
            <ul class="checklist">
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Falta de conexão emocional</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Comunicação constante com conflitos</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Problemas recorrentes nunca resolvidos</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Traição ou quebra de confiança</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Diferenças em planos de vida</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Sexualidade e intimidade comprometidas</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Eventos traumáticos ou mudanças bruscas</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Desejo de separação sem clareza</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Entre outros</li>
            </ul>{casal_card_more}
          </article>
          <article class="carousel__slide card card--list" aria-roledescription="slide" aria-label="2 de 2">
            <h3 class="card__title">Terapia Individual</h3>
            <ul class="checklist">
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Ansiedade</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Depressão</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Baixa autoestima</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Comunicação ineficaz</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Disfunção sexual</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Transtornos alimentares</li>
              <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Entre outros</li>
            </ul>
          </article>
        </div>
      </div>
      <div class="carousel__controls">
        <button class="carousel__btn" type="button" data-prev aria-label="Slide anterior"><svg class="icon" aria-hidden="true"><use href="#i-chev-l"/></svg></button>
        <div class="carousel__dots" role="group" aria-label="Escolher slide"></div>
        <button class="carousel__btn" type="button" data-next aria-label="Próximo slide"><svg class="icon" aria-hidden="true"><use href="#i-chev-r"/></svg></button>
      </div>
    </div>
  </div>

  <div class="approach-wrap">
    <div class="container">
      <aside class="approach" aria-labelledby="abordagens-titulo">
        <div class="approach__text">
          <h3 id="abordagens-titulo" class="approach__title">Minhas Abordagens</h3>
          <p>Atuação baseada na Terapia Cognitivo-Comportamental, abordagem estruturada que busca a reconstrução cognitiva sobre emoções e comportamentos.</p>
        </div>
        <a class="btn btn--ghost" href="{wa_href}" target="_blank" rel="noopener">Entrar em Contato</a>
      </aside>
    </div>
  </div>
</section>

{mission_html}
<!-- ============ COMO FUNCIONAM AS SESSÕES ============ -->
<section class="sessions on-dark section" id="atendimento" aria-labelledby="sessoes-titulo">
  <div class="container">
    <header class="section-head section-head--light">
      <p class="eyebrow eyebrow--light">Atendimento</p>
      <h2 id="sessoes-titulo" class="h2">Como funcionam as minhas sessões!</h2>
    </header>

    <div class="sessions__grid">
      <div class="carousel carousel--sessions" data-carousel data-per="2" role="region" aria-roledescription="carrossel" aria-label="Formato das sessões">
        <div class="carousel__viewport" tabindex="0">
          <div class="carousel__track">
            <article class="carousel__slide card card--icon card--left" aria-roledescription="slide" aria-label="1 de 2">
              <span class="icon-arch" aria-hidden="true"><svg class="icon"><use href="#i-usercheck"/></svg></span>
              <h3 class="card__title">Atendimento Particular</h3>
              <ul class="checklist">
                <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Individual e de casal, para adolescentes e adultos</li>
                <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>Atendimento semanal ou a cada dez dias</li>
                <li><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg>50 minutos por sessão</li>
              </ul>
            </article>
            <article class="carousel__slide card card--icon card--left" aria-roledescription="slide" aria-label="2 de 2">
              <span class="icon-arch" aria-hidden="true"><svg class="icon"><use href="#i-monitor"/></svg></span>
              <h3 class="card__title">Modalidade de Atendimento</h3>
              <p>As sessões podem ser online ou presenciais, sempre com todo sigilo e segurança.</p>
              <p>Mais conforto, privacidade e flexibilidade para você cuidar da sua saúde mental e do seu bem-estar.</p>
            </article>
          </div>
        </div>
        <div class="carousel__controls">
          <button class="carousel__btn" type="button" data-prev aria-label="Slide anterior"><svg class="icon" aria-hidden="true"><use href="#i-chev-l"/></svg></button>
          <div class="carousel__dots" role="group" aria-label="Escolher slide"></div>
          <button class="carousel__btn" type="button" data-next aria-label="Próximo slide"><svg class="icon" aria-hidden="true"><use href="#i-chev-r"/></svg></button>
        </div>
      </div>

      <figure class="sessions__photo arch">
        <img src="{prefix}img/sessoes.webp" width="521" height="694" loading="lazy" alt="Thalita Macedo, de blazer branco, segurando um tablet ao ar livre">
      </figure>
    </div>
  </div>
</section>

<!-- ============ FAQ ============ -->
<section class="faq section" id="duvidas" aria-labelledby="faq-titulo">
  <div class="container container--narrow">
    <header class="section-head">
      <h2 id="faq-titulo" class="h2">FAQ</h2>
      <p class="section-head__sub section-head__sub--plain">Perguntas frequentes</p>
    </header>

    <div class="faq__list">
{faq_html}
    </div>
  </div>
</section>

<!-- ============ DEPOIMENTOS ============ -->
<section class="testi section" aria-labelledby="depoimentos-titulo">
  <div class="container">
    <header class="section-head">
      <p class="eyebrow">Depoimentos</p>
      <h2 id="depoimentos-titulo" class="h2">Histórias Transformadas</h2>
      <p class="section-head__sub section-head__sub--plain">Leia relatos de alguns dos meus pacientes.</p>
      <div class="rating">
        <span class="rating__stars" role="img" aria-label="5 estrelas de 5"><svg class="icon"><use href="#i-star"/></svg><svg class="icon"><use href="#i-star"/></svg><svg class="icon"><use href="#i-star"/></svg><svg class="icon"><use href="#i-star"/></svg><svg class="icon"><use href="#i-star"/></svg></span>
        <span class="rating__text">Avaliação 5.0 dos meus pacientes</span>
      </div>
    </header>

    <div class="testi__grid">
      <figure class="testi__photo">
        <img src="{prefix}img/depoimento.webp" width="900" height="1200" loading="lazy" alt="Thalita Macedo sentada, de blazer verde, ao lado de um notebook">
      </figure>

      <div class="testi__card">
        <svg class="testi__quote icon" aria-hidden="true"><use href="#i-quote"/></svg>
        <div class="carousel carousel--testi" data-carousel data-per="1" data-autoplay="5000" data-loop role="region" aria-roledescription="carrossel" aria-label="Depoimentos de pacientes">
          <div class="carousel__viewport" tabindex="0">
            <div class="carousel__track">
              <figure class="carousel__slide testi__slide" aria-roledescription="slide" aria-label="1 de 4">
                <blockquote><p>"A terapia de casais nos ajudou a resgatar o diálogo e a confiança. Hoje, nos sentimos mais próximos do que nunca."</p></blockquote>
                <figcaption>Paciente</figcaption>
              </figure>
              <figure class="carousel__slide testi__slide" aria-roledescription="slide" aria-label="2 de 4">
                <blockquote><p>"Chegamos cheios de dúvidas e mágoas, mas saímos com mais clareza, respeito e vontade de recomeçar juntos."</p></blockquote>
                <figcaption>Paciente</figcaption>
              </figure>
              <figure class="carousel__slide testi__slide" aria-roledescription="slide" aria-label="3 de 4">
                <blockquote><p>"Foi um divisor de águas para o nosso relacionamento. Aprendemos a ouvir de verdade e a lidar com os conflitos de forma saudável."</p></blockquote>
                <figcaption>Paciente</figcaption>
              </figure>
              <figure class="carousel__slide testi__slide" aria-roledescription="slide" aria-label="4 de 4">
                <blockquote><p>"Gratidão por nos ajudar a fortalecer nossa relação e construir uma convivência mais saudável."</p></blockquote>
                <figcaption>Paciente</figcaption>
              </figure>
            </div>
          </div>
          <div class="carousel__controls carousel__controls--dots-only">
            <button class="carousel__btn" type="button" data-prev aria-label="Depoimento anterior"><svg class="icon" aria-hidden="true"><use href="#i-chev-l"/></svg></button>
            <div class="carousel__dots" role="group" aria-label="Escolher depoimento"></div>
            <button class="carousel__btn" type="button" data-next aria-label="Próximo depoimento"><svg class="icon" aria-hidden="true"><use href="#i-chev-r"/></svg></button>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

{pillar_locations_html}
<!-- ============ CONTATO ============ -->
<section class="contact section" id="contato" aria-labelledby="contato-titulo">
  <div class="contact__watermark" aria-hidden="true"><span>PSICOLOGIA</span><span>PSICOLOGIA</span></div>
  <div class="container">
    <div class="contact__card">
      <div class="contact__text">
        <h2 id="contato-titulo" class="h2">Vamos conversar!</h2>
        <p>Entender e viver de acordo com o que realmente importa para você pode trazer maior satisfação e propósito.</p>
        <p>Quero te convidar para agendar uma sessão, onde poderemos explorar como construir uma vida mais alinhada com seus valores.</p>
        <p>Vamos juntos nessa caminhada!</p>
        <ul class="contact__links">
          <li>
            <a href="{wa_href}" target="_blank" rel="noopener">
              <svg class="icon" aria-hidden="true"><use href="#i-wa"/></svg>
              <span><strong>{phone["display"]}</strong><small>pelo whatsapp</small></span>
            </a>
          </li>
          <li>
            <a href="https://www.instagram.com/thalitamacedopsi/" target="_blank" rel="noopener">
              <svg class="icon" aria-hidden="true"><use href="#i-ig"/></svg>
              <span><strong>Siga-me</strong><small>no instagram</small></span>
            </a>
          </li>
        </ul>
      </div>
      <figure class="contact__photo">
        <img src="{prefix}img/contato.webp" width="552" height="540" loading="lazy" alt="Thalita Macedo sentada em uma poltrona, de terno branco, sorrindo">
      </figure>
    </div>
  </div>
</section>

</main>

<!-- ============ RODAPÉ ============ -->
<footer class="site-footer">
  <a class="site-footer__logo" href="{logo_href}" aria-label="{footer_logo_aria}">
    <img src="{prefix}img/logo-rodape.svg" width="640" height="372" loading="lazy" alt="Thalita Macedo, Psicóloga CRP 03/22065">
  </a>
  <p class="site-footer__copy">Copyright © <span data-year>2026</span> Thalita Macedo · CRP 03/22065 - Todos os direitos reservados.</p>
</footer>

<!-- Botões flutuantes -->
<a class="fab fab--wa" href="{wa_href}" target="_blank" rel="noopener" aria-label="Chamar no WhatsApp"><svg class="icon" aria-hidden="true"><use href="#i-wa"/></svg></a>
<button class="fab fab--up" type="button" aria-label="Voltar ao topo" hidden><svg class="icon" aria-hidden="true"><use href="#i-up"/></svg></button>

<script src="{prefix}js/ui.js" defer></script>
<script src="{prefix}js/nav.js" defer></script>
<script src="{prefix}js/carousel.js" defer></script>
</body>
</html>
"""


def build_sitemap() -> str:
    entries = []
    for p in PAGES:
        entries.append(
            "  <url>\n"
            f"    <loc>{p['url']}</loc>\n"
            f"    <lastmod>{LASTMOD}</lastmod>\n"
            "    <image:image>\n"
            f"      <image:loc>{IMG_1X1}</image:loc>\n"
            "    </image:image>\n"
            "  </url>"
        )
    body = "\n".join(entries)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"{body}\n"
        "</urlset>\n"
    )


def main() -> None:
    for page in PAGES:
        dest = ROOT / page["path"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render_page(page), encoding="utf-8", newline="\n")
        print(f"ok   {page['path']}")
    (ROOT / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8", newline="\n")
    print("ok   sitemap.xml")


if __name__ == "__main__":
    main()
