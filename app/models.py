import json
import requests
from config import Config
import os
import re
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Use cross-platform path handling
basedir = os.path.join(os.path.abspath(os.path.dirname(__file__)), "templates", "data.json")

def getgrouplist():
    payload = {
        "jsonrpc": "2.0",
        "method": "hostgroup.get",
        "params": {
            "output": ["groupid", "name"],
        },
        "auth": Config.hash_password,
        "id": 1,
    }

    try:
        response = requests.post(Config.url, json=payload, headers=Config.header)
        response.raise_for_status()
        result = response.json()
        if 'result' in result:
            return result['result']
        else:
            logger.error("Error in getgrouplist: 'result' key not found in response")
            return []
    except Exception as e:
        logger.error(f"Error in getgrouplist: {e}")
        return []


def gethostlist(groupid):
    payload = {
        "jsonrpc": "2.0",
        "method": "host.get",
        "params": {
            "output": ["hostid", "name"],
            "groupids": groupid,
        },
        "auth": Config.hash_password,
        "id": 1,
    }
    try:
        response = requests.post(Config.url, json=payload, headers=Config.header)
        response.raise_for_status()
        result = response.json()
        listofhost = {}
        if 'result' in result:
            for host in result['result']:
                listofhost[host['name']] = host['hostid']
        else:
            logger.error("Error in gethostlist: 'result' key not found")
        return listofhost
    except Exception as e:
        logger.error(f"Error in gethostlist: {e}")
        return {}


def getitemlist(hostid):
    payload = {
        "jsonrpc": "2.0",
        "method": "item.get",
        "params": {
            "output": ["itemids", "key_"],
            "hostids": hostid,
        },
        "auth": Config.hash_password,
        "id": 1,
    }
    try:
        response = requests.post(Config.url, json=payload, headers=Config.header)
        response.raise_for_status()
        result = response.json()
        listofitem = {}
        if 'result' in result:
            for item in result['result']:
                listofitem[item['key_']] = item['itemid']
        else:
             logger.error("Error in getitemlist: 'result' key not found")
        return listofitem
    except Exception as e:
        logger.error(f"Error in getitemlist: {e}")
        return {}


def getitemvalue(keyid):
    payload = {
        "jsonrpc": "2.0",
        "method": "history.get",
        "params": {
            "output": "extend",
            "history": 3,
            "itemids": keyid,
            "sortfield": "clock",
            "sortorder": "DESC",
            "limit": 1,
        },
        "auth": Config.hash_password,
        "id": 1,
    }
    try:
        response = requests.post(Config.url, json=payload, headers=Config.header)
        response.raise_for_status()
        result = response.json()
        valueofkey = {}
        if 'result' in result:
            for key in result['result']:
                valueofkey[key['itemid']] = key['value']
        else:
            logger.error("Error in getitemvalue: 'result' key not found")
        return valueofkey
    except Exception as e:
        logger.error(f"Error in getitemvalue: {e}")
        return {}


def secondtoday(seconds):
    seconds = int(seconds)
    minute = (seconds // 60) % 60
    hour = ((seconds // 60) // 60) % 24
    day = ((seconds // 60) // 60) // 24
    return [minute, hour, day]


def showvalues(datadir):
    listofgroup = {}
    for groupid in Config.groupid:
        hostlist = gethostlist(groupid)
        if not hostlist:
             continue

        listofhost = []
        for hostname in Config.listofhost:
            if hostname not in hostlist:
                logger.warning(f"Hostname {hostname} not found in group {groupid}")
                continue

            listofitem = []
            listofnetwork = []
            networkflow = 0
            hostid = hostlist[hostname]
            itemlist = getitemlist(hostid)
            if not itemlist:
                logger.warning(f"No items found for host {hostname}")
                continue

            for itemkey in itemlist.keys():
                networktrue = re.match(r'ifOutOctets.*WAN.*', itemkey)
                quanzhou = re.match(r'ifOutOctets.*1/0/23.*', itemkey)
                if itemkey == 'sysUpTime':
                    itemid = itemlist[itemkey]
                    itemvalue = getitemvalue(itemid)
                    if itemvalue and itemid in itemvalue:
                        listofitem.append(itemvalue[itemid])
                    else:
                        listofitem.append('0')
                elif itemkey == 'icmpping':
                    itemid = itemlist[itemkey]
                    itemvalue = getitemvalue(itemid)
                    if itemvalue and itemid in itemvalue:
                        listofitem.append(itemvalue[itemid])
                    else:
                        listofitem.append('0')
                elif networktrue or quanzhou:
                    itemid = itemlist[itemkey]
                    itemvalue = getitemvalue(itemid)
                    if itemvalue and itemid in itemvalue:
                        listofnetwork.append(itemvalue[itemid])
                    else:
                        listofnetwork.append('0')
                else:
                    continue
            for i in range(0, len(listofnetwork)):
                networkflow += int(listofnetwork[i])
            listofitem.append(networkflow / 1024 / 1024.00)
            listofhost.append(listofitem)
        listofgroup[groupid] = listofhost

    try:
        with open(datadir, 'w') as f:
            json.dump(listofgroup, f)
    except IOError as e:
        logger.error(f"Error writing to {datadir}: {e}")
