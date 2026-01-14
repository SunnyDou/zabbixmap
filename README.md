# Zabbix Firewall Map

[English](#english) | [中文](#chinese)

<a name="english"></a>
## English

Using Python to call the ZABBIX API interface, showing the status of different regions of the firewall on a Baidu map.

### Requirements

This code requires **Python 2.7.9**.

Operating environment dependencies are listed in `requirement.txt`.

### Installation

Install the required packages:

```bash
pip install -r requirement.txt
```

### Configuration

Most settings are configured in `Config.py`. You need to define these yourself.

### Usage

**Debug Mode**

To run the program in debug mode:

```bash
python manage.py runserver -h 0.0.0.0 -p 80
```
*(Note: Use `-h` for host configuration)*

**Production Environment**

For production, it is recommended to use Flask + uWSGI + nginx.

### Changelog

See [CHANGELOG.md](CHANGELOG.md).

---

<a name="chinese"></a>
## 中文 (Chinese)

使用 Python 调用 ZABBIX API 接口，在百度地图上显示防火墙不同区域的状态。

### 要求

此代码需要 **Python 2.7.9**。

运行环境依赖项在 `requirement.txt` 中列出。

### 安装

安装所需的包：

```bash
pip install -r requirement.txt
```

### 配置

大多数设置在 `Config.py` 文件中完成。你需要自己定义这些设置。

### 用法

**调试模式**

要在调试模式下运行程序：

```bash
python manage.py runserver -h 0.0.0.0 -p 80
```
*(注意：使用 `-h` 配置主机地址)*

**生产环境**

建议使用 Flask + uWSGI + nginx 发布程序。

### 更新日志

查看 [CHANGELOG.md](CHANGELOG.md)。
