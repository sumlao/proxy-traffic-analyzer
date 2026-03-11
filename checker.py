import requests
import tkinter as tk
from concurrent.futures import ThreadPoolExecutor, as_completed


# ── Sources ──────────────────────────────────────────────────────────────────

def get_proxies_from_github():
    urls = [
        "https://raw.githubusercontent.com/mmpx12/proxy-list/master/https.txt",
        "https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks4.txt",
        "https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks5.txt",
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt",
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt",
        "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt",
        "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/https.txt",
        "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks4.txt",
        "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks5.txt",
        "https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list-raw.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks4.txt",
        "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt",
        "https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt",
        "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS4_RAW.txt",
        "https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS5_RAW.txt",
        "https://raw.githubusercontent.com/almroot/proxylist/master/list.txt",
        "https://raw.githubusercontent.com/andigwandi/free-proxy/main/proxy_list.txt",
    ]
    all_proxies = []
    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            lines = [line.strip() for line in response.text.splitlines() if line.strip()]
            # detect socks from url
            if "socks4" in url:
                lines = [f"socks4://{p}" if not p.startswith("socks") else p for p in lines]
            elif "socks5" in url:
                lines = [f"socks5://{p}" if not p.startswith("socks") else p for p in lines]
            all_proxies.extend(lines)
            print(f"Fetched {len(lines)} proxies from {url.split('/')[-1]}")
        except Exception as e:
            print(f"Failed to fetch {url.split('/')[-1]}: {e}")
    return all_proxies


def get_proxies_from_geonode():
    all_proxies = []
    page = 1
    print("Fetching from GeoNode API...")
    while True:
        try:
            url = f"https://proxylist.geonode.com/api/proxy-list?limit=500&page={page}&sort_by=lastChecked&sort_type=desc"
            response = requests.get(url, timeout=10)
            data = response.json()
            entries = data.get("data", [])
            if not entries:
                break
            for entry in entries:
                ip = entry.get("ip")
                port = entry.get("port")
                for protocol in entry.get("protocols", []):
                    if protocol in ("http", "https"):
                        all_proxies.append(f"{ip}:{port}")
                    elif protocol == "socks4":
                        all_proxies.append(f"socks4://{ip}:{port}")
                    elif protocol == "socks5":
                        all_proxies.append(f"socks5://{ip}:{port}")
            print(f"GeoNode page {page}: fetched {len(entries)} proxies")
            if page >= data.get("total", 1) // 500 + 1:
                break
            page += 1
        except Exception as e:
            print(f"Failed to fetch GeoNode page {page}: {e}")
            break
    return all_proxies


def get_proxies_from_proxyscrape():
    urls = [
        "https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all",
        "https://api.proxyscrape.com/v2/?request=getproxies&protocol=socks4&timeout=10000&country=all",
        "https://api.proxyscrape.com/v2/?request=getproxies&protocol=socks5&timeout=10000&country=all",
    ]
    all_proxies = []
    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            proxies = [line.strip() for line in response.text.splitlines() if line.strip()]
            protocol = url.split("protocol=")[1].split("&")[0]
            if protocol in ("socks4", "socks5"):
                proxies = [f"{protocol}://{p}" for p in proxies]
            all_proxies.extend(proxies)
            print(f"Fetched {len(proxies)} {protocol} proxies from ProxyScrape")
        except Exception as e:
            print(f"Failed to fetch from ProxyScrape: {e}")
    return all_proxies


def get_proxies_from_openproxy():
    urls = [
        "https://openproxy.space/list/http",
        "https://openproxy.space/list/socks4",
        "https://openproxy.space/list/socks5",
    ]
    all_proxies = []
    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            proxies = [line.strip() for line in response.text.splitlines() if line.strip()]
            protocol = url.split("/")[-1]
            if protocol in ("socks4", "socks5"):
                proxies = [f"{protocol}://{p}" for p in proxies]
            all_proxies.extend(proxies)
            print(f"Fetched {len(proxies)} {protocol} proxies from OpenProxy")
        except Exception as e:
            print(f"Failed to fetch from OpenProxy: {e}")
    return all_proxies


def get_proxies_from_tor():
    # Tor runs locally on 127.0.0.1:9050
    # Each request through it uses a different exit node
    print("Adding Tor proxy (make sure Tor is running)...")
    return ["socks5://127.0.0.1:9050"]


def get_proxies_from_file():
    with open("proxies.txt", "r") as f:
        proxies = [line.strip() for line in f if line.strip()]
    print(f"Loaded {len(proxies)} proxies from proxies.txt\n")
    return proxies


def get_all_proxies(include_tor=False):
    print("Fetching from all sources...\n")
    all_proxies = []
    all_proxies.extend(get_proxies_from_github())
    all_proxies.extend(get_proxies_from_geonode())
    all_proxies.extend(get_proxies_from_proxyscrape())
    all_proxies.extend(get_proxies_from_openproxy())
    if include_tor:
        all_proxies.extend(get_proxies_from_tor())
    all_proxies = list(set(all_proxies))
    print(f"\nTotal unique proxies from all sources: {len(all_proxies)}\n")
    return all_proxies


# ── GUI ───────────────────────────────────────────────────────────────────────

def ask_source():
    choice = {"value": None, "tor": False}

    root = tk.Tk()
    root.title("Proxy Source")
    root.geometry("360x280")
    root.resizable(False, False)
    root.eval('tk::PlaceWindow . center')

    tk.Label(root, text="Where do you want to get proxies from?", wraplength=320, pady=10).pack()

    tor_var = tk.BooleanVar()
    tk.Checkbutton(root, text="Include Tor (must have Tor running)", variable=tor_var).pack(pady=5)

    def pick_all():
        choice["value"] = "all"
        choice["tor"] = tor_var.get()
        root.destroy()

    def pick_github():
        choice["value"] = "github"
        choice["tor"] = tor_var.get()
        root.destroy()

    def pick_geonode():
        choice["value"] = "geonode"
        choice["tor"] = tor_var.get()
        root.destroy()

    def pick_file():
        choice["value"] = "file"
        root.destroy()

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=5)
    tk.Button(btn_frame, text="All Sources (best)", width=20, command=pick_all).grid(row=0, column=0, columnspan=2, pady=5)
    tk.Button(btn_frame, text="GitHub repos", width=18, command=pick_github).grid(row=1, column=0, padx=8, pady=5)
    tk.Button(btn_frame, text="GeoNode (live API)", width=18, command=pick_geonode).grid(row=1, column=1, padx=8, pady=5)
    tk.Button(btn_frame, text="proxies.txt (my list)", width=18, command=pick_file).grid(row=2, column=0, columnspan=2, pady=5)

    root.mainloop()
    return choice


# ── Checker ───────────────────────────────────────────────────────────────────

def check_proxy(proxy, index, total):
    try:
        if proxy.startswith("socks"):
            proxy_url = proxy
        else:
            proxy_url = f"http://{proxy}"

        proxies = {
            "http": proxy_url,
            "https": proxy_url
        }

        r = requests.get(
            "https://httpbin.org/ip",
            proxies=proxies,
            timeout=3
        )
        if r.status_code == 200:
            print(f"[{index + 1}/{total}] ✓ Live: {proxy}")
            return True, proxy
        else:
            print(f"[{index + 1}/{total}] ✗ Dead: {proxy}")
            return False, proxy
    except:
        print(f"[{index + 1}/{total}] ✗ Timed out: {proxy}")
        return False, proxy


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    choice = ask_source()
    source = choice["value"]
    include_tor = choice["tor"]

    if source == "all":
        proxies = get_all_proxies(include_tor=include_tor)
    elif source == "github":
        proxies = get_proxies_from_github()
        if include_tor:
            proxies.extend(get_proxies_from_tor())
        proxies = list(set(proxies))
    elif source == "geonode":
        proxies = get_proxies_from_geonode()
        if include_tor:
            proxies.extend(get_proxies_from_tor())
        proxies = list(set(proxies))
    else:
        proxies = get_proxies_from_file()

    total = len(proxies)
    live = []

    print(f"Checking {total} proxies...\n")

    with ThreadPoolExecutor(max_workers=200) as executor:
        futures = {
            executor.submit(check_proxy, proxy, i, total): proxy
            for i, proxy in enumerate(proxies)
        }
        for future in as_completed(futures):
            result, proxy = future.result()
            if result:
                live.append(proxy)

    with open("live_proxies.txt", "w") as f:
        f.write("\n".join(live))

    print(f"\n{len(live)}/{total} proxies are live — live_proxies.txt updated")


if __name__ == "__main__":
    main()