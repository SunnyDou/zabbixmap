# -*- coding: utf-8 -*

from flask import render_template
from . import main
from ..models import showvalues, basedir
from config import Config
import os
import json


@main.route('/zabbixmap')
def zabbixmap():
    if not os.path.exists(basedir):
        showvalues(basedir)

    try:
        with open(basedir, 'r') as f:
            showvalue = json.dumps(json.load(f))
    except (IOError, json.JSONDecodeError):
        # Fallback if file is empty or corrupted, try to refresh
        showvalues(basedir)
        try:
             with open(basedir, 'r') as f:
                showvalue = json.dumps(json.load(f))
        except:
             showvalue = "{}" # Return empty JSON if everything fails

    return render_template("index.html", site_info=json.dumps(Config.site_info), showvalue=showvalue)
