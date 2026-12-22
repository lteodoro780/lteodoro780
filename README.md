<a href="https://lteodoro780.github.io/"><img src="assets/banner-luis.gif" alt="Luis O. Florencio, Analista de Infraestrutura de TI" width="100%"></a>

<p align="center"><a href="https://lteodoro780.github.io/">Portfólio</a> · <a href="https://lteodoro780.github.io/curriculo.html">Currículo</a> · <a href="https://www.linkedin.com/in/luis-o-florencio/">LinkedIn</a> · <a href="mailto:lteodoro780@gmail.com">E-mail</a> · <a href="#english">English</a></p>

`$ whoami`

Sou **Luis O. Florencio**, analista de infraestrutura de TI em Três Corações, MG. Trabalho na área desde 2021. Liderei a migração de **mais de 300 estações para Linux** e desenvolvo ferramentas para automatizar tarefas de suporte.

`$ ls ~/stack`

- `infra/` Linux, Windows Server, Active Directory, GPO, VLAN e pfSense
- `operacao/` Zabbix, GLPI, OCS Inventory e Docker
- `codigo/` Bash, PowerShell, Python, Django, FastAPI e GitHub Actions
- `estudando/` Terraform e Ansible

## ~/projetos

Toque em uma unidade para abrir o projeto. O [teste diário dos links](https://github.com/lteodoro780/lteodoro780/actions/workflows/painel.yml) verifica se as páginas respondem.

<p align="center"><img src="https://raw.githubusercontent.com/lteodoro780/lteodoro780/output/topo.svg" alt="Rack de projetos e resultado da última verificação dos links" width="100%" align="top"><a href="https://lteodoro780.github.io/casos/migracao-kubuntu.html"><img src="assets/rack/kubuntu.svg" alt="Kubuntu em 300+ estações: migração para Linux com Active Directory" width="100%" align="top"></a><a href="https://github.com/lteodoro780/SENTINELA-AI"><img src="assets/rack/sentinela.svg" alt="Sentinela 2.0: IA local que consulta Zabbix e GLPI" width="100%" align="top"></a><a href="https://lteodoro780.github.io/demos/mapa-cftv/index.html"><img src="assets/rack/mapa-cftv.svg" alt="Mapa CFTV em 3D: demo com câmeras, cones e pontos cegos" width="100%" align="top"></a><a href="https://github.com/lteodoro780/sistema-selos-veiculares"><img src="assets/rack/selos.svg" alt="Selos Veiculares: selo em PDF e consulta por QR Code" width="100%" align="top"></a><a href="https://github.com/lteodoro780/vanguardeira-project"><img src="assets/rack/vanguardeira.svg" alt="Sala Vanguardeira: 60+ TV Boxes viraram estações Linux" width="100%" align="top"></a><a href="https://github.com/lteodoro780/lamina-rubra"><img src="assets/rack/lamina-rubra.svg" alt="Lamina Rubra: jogo J2ME de 2007 em um motor novo" width="100%" align="top"></a><img src="assets/rack/base.svg" alt="" width="100%" align="top"></p>

## ~/status

<img src="https://raw.githubusercontent.com/lteodoro780/lteodoro780/output/painel.svg" alt="Painel com o estado do CI, a última mudança e um detalhe de cada projeto, atualizado todo dia" width="100%">

<p align="center"><a href="https://github.com/lteodoro780/SENTINELA-AI">Sentinela</a> · <a href="https://github.com/lteodoro780/sistema-selos-veiculares">Selos Veiculares</a> · <a href="https://github.com/lteodoro780/hermes-security-portable">Hermes Security</a> · <a href="https://github.com/lteodoro780/lamina-rubra">Lamina Rubra</a></p>

## ~/problema-resolvido

**Estações clonadas com o mesmo nome na rede**

Ao clonar a imagem do Kubuntu, as estações herdaram o mesmo nome e passaram a disputar o registro no DHCP. Automatizei a nomeação com Bash e GPO, usando a convenção de setores da rede e o endereço atribuído na implantação.

**E se o cabo e o Wi-Fi estiverem ativos?** Para identificar a interface de gestão, consulte a rota até um destino interno conhecido. No exemplo, substitua o endereço de documentação pelo destino do seu ambiente.

```bash
ip -4 route get 192.0.2.10
```

Confira a interface (`dev`) e o IPv4 de origem (`src`) com o inventário. Se a rota for inesperada ou o nome já existir, interrompa a implantação. A relação entre setor e sub-rede depende do plano de endereçamento local.

[Ver a migração, os critérios de aceite e a reversão](https://github.com/lteodoro780/tluizlabs/blob/main/kubuntu-enterprise/deployment-300-estacoes.md)

## ~/trajeto

<img src="assets/trajeto.svg" alt="Trajeto de carreira: infraestrutura de TI desde 2021; em 2025, migração de 300+ estações para Linux e Linux embarcado; em 2026, sistemas próprios e graduação em ADS; agora, Terraform e Ansible; próximos passos, AWS, observabilidade com Prometheus e Grafana e CI/CD" width="100%">

<a name="english"></a>
<details>
<summary><strong>English · About me and my projects</strong></summary>

I have worked in IT infrastructure since 2021, across Linux, Windows Server, Active Directory, networking and monitoring. I led a [Kubuntu rollout to 300+ workstations](https://lteodoro780.github.io/casos/migracao-kubuntu.html) and built [Sentinela](https://github.com/lteodoro780/SENTINELA-AI), a local AI that queries Zabbix and GLPI and asks for human approval before any change. You can also try the [3D CCTV map demo](https://lteodoro780.github.io/demos/mapa-cftv/index.html).

</details>
