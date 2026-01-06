from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/live/ver.php', methods=['GET'])
def version_check():
    response = {
        "appstore_url": "https://discord.gg/freefirebeta",
        "billboard_msg": "Servidor em manutencao | Server under maintenance | ...",
        "cdn_url": "https://dl.cdn.freefiremobile.com/live/ABHotUpdates/",
        "client_ip": request.remote_addr,
        "code": 0,
        "country_code": "BR",
        "force_to_restart_app": False,
        "gdpr_version": 2,
        "is_firewall_open": False,
        "is_review_server": False,
        "is_server_open": True,
        "maintenance_announcement": "",
        "maintenance_region": "",
        "query_params": {
            "appstore": request.args.get('appstore', 'official'),
            "device": request.args.get('device', 'android'),
            "lang": request.args.get('lang', 'pt-br'),
            "version": request.args.get('version', '2.20.1')
        },
        "remote_option_version": "1.0.0",
        "remote_version": "1.25.3",
        "server_url": "https://seuservidor.com/"  # Altere para o seu servidor
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)