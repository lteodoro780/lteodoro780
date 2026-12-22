<a href="https://lteodoro780.github.io/"><img src="assets/banner-luis.gif" alt="Luis O. Florencio, Analista de Infraestrutura de TI" width="100%"></a>

<p align="center"><a href="https://lteodoro780.github.io/">Portfólio</a> · <a href="https://lteodoro780.github.io/curriculo.html">Currículo</a> · <a href="https://www.linkedin.com/in/luis-o-florencio/">LinkedIn</a> · <a href="mailto:lteodoro780@gmail.com">E-mail</a> · <a href="#english">English</a></p>

```console
$ whoami
Luis O. Florencio, analista de infraestrutura de TI em Três Corações, MG

$ cat sobre.txt
Trabalho com infraestrutura desde 2021. Liderei a migração de mais de 300
estações para Linux e escrevo sistemas para o que a rotina de suporte repete.

$ ls ~/stack
infra/      linux  windows-server  active-directory  gpo  vlan  pfsense
operacao/   zabbix  glpi  ocs-inventory  docker
codigo/     bash  powershell  python  django  fastapi  github-actions
estudando/  terraform  ansible
```

## ~/projetos

Cada unidade do rack abre um projeto.

<p align="center"><img src="assets/rack/topo.svg" alt="Rack de projetos" width="100%" align="top"><a href="https://lteodoro780.github.io/casos/migracao-kubuntu.html"><img src="assets/rack/kubuntu.svg" alt="Kubuntu em 300+ estações: migração para Linux com Active Directory" width="100%" align="top"></a><a href="https://github.com/lteodoro780/SENTINELA-AI"><img src="assets/rack/sentinela.svg" alt="Sentinela 2.0: IA local que consulta Zabbix e GLPI" width="100%" align="top"></a><a href="https://lteodoro780.github.io/demos/mapa-cftv/index.html"><img src="assets/rack/mapa-cftv.svg" alt="Mapa CFTV em 3D: demo com câmeras, cones e pontos cegos" width="100%" align="top"></a><a href="https://github.com/lteodoro780/sistema-selos-veiculares"><img src="assets/rack/selos.svg" alt="Selos Veiculares: selo em PDF e consulta por QR Code" width="100%" align="top"></a><a href="https://github.com/lteodoro780/vanguardeira-project"><img src="assets/rack/vanguardeira.svg" alt="Sala Vanguardeira: 60+ TV Boxes viraram estações Linux" width="100%" align="top"></a><a href="https://github.com/lteodoro780/lamina-rubra"><img src="assets/rack/lamina-rubra.svg" alt="Lamina Rubra: jogo J2ME de 2007 em um motor novo" width="100%" align="top"></a><img src="assets/rack/base.svg" alt="" width="100%" align="top"></p>

## ~/status

<img src="https://raw.githubusercontent.com/lteodoro780/lteodoro780/output/painel.svg" alt="Painel com o estado do CI, a última mudança e um detalhe de cada projeto, atualizado todo dia" width="100%">

<p align="center"><a href="https://github.com/lteodoro780/SENTINELA-AI">Sentinela</a> · <a href="https://github.com/lteodoro780/sistema-selos-veiculares">Selos Veiculares</a> · <a href="https://github.com/lteodoro780/hermes-security-portable">Hermes Security</a> · <a href="https://github.com/lteodoro780/lamina-rubra">Lamina Rubra</a></p>

## ~/problema-resolvido

**Estações clonadas com o mesmo nome na rede**

- **Sintoma:** depois da clonagem, várias máquinas disputavam o mesmo registro no DHCP.
- **Causa:** a imagem levava o mesmo hostname para todas as estações.
- **Solução:** um script Bash, disparado por GPO após a instalação, monta um nome único com a VLAN do setor e o final do IP.

```bash
IP=$(hostname -I | awk '{print $1}')
hostnamectl set-hostname "kb-vlan$(echo "$IP" | cut -d. -f3)-pc$(echo "$IP" | cut -d. -f4)"
```

O padrão de nome acima é ilustrativo. A [documentação da migração](https://github.com/lteodoro780/tluizlabs/blob/main/kubuntu-enterprise/deployment-300-estacoes.md) tem o processo completo.

## ~/trajeto

<img src="assets/trajeto.svg" alt="Trajeto de carreira: infraestrutura de TI desde 2021, migração de 300+ estações para Linux, Linux embarcado em 2025, sistemas próprios e graduação em ADS em 2026, Terraform e Ansible em estudo agora e um laboratório público de infraestrutura como código como próximo passo" width="100%">

## English

I have worked in IT infrastructure since 2021, across Linux, Windows Server, Active Directory, networking and monitoring. I led a [Kubuntu rollout to 300+ workstations](https://lteodoro780.github.io/casos/migracao-kubuntu.html) and built [Sentinela](https://github.com/lteodoro780/SENTINELA-AI), a local AI that queries Zabbix and GLPI and asks for human approval before any change. You can also try the [3D CCTV map demo](https://lteodoro780.github.io/demos/mapa-cftv/index.html).
