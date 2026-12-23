"""Panen metadata + abstrak dari OpenAlex untuk satu kueri, simpan JSONL."""
import json, sys, time, urllib.parse, urllib.request

def abstrak(inv):
    if not inv: return ""
    pos = [(i, w) for w, idx in inv.items() for i in idx]
    return " ".join(w for _, w in sorted(pos))

def ambil(kueri, dari, maks, out, cakupan="title_and_abstract.search"):
    hal, n, total = 1, 0, 1
    with open(out, "w") as f:
        while n < min(maks, total):
            p = {"filter": f"{cakupan}:{kueri},from_publication_date:{dari}-01-01",
                 "per-page": 100, "page": hal,
                 "select": "id,doi,title,publication_year,type,authorships,primary_location,open_access,ids,cited_by_count,is_retracted,abstract_inverted_index,language"}
            url = "https://api.openalex.org/works?" + urllib.parse.urlencode(p)
            for coba in range(4):
                try:
                    d = json.load(urllib.request.urlopen(url, timeout=30)); break
                except Exception as e:
                    if coba == 3: raise
                    time.sleep(2 * (coba + 1))
            for w in d["results"]:
                src = ((w.get("primary_location") or {}).get("source") or {})
                rec = {"id": w["id"], "doi": w.get("doi"), "judul": w.get("title"), "tahun": w.get("publication_year"),
                       "tipe": w.get("type"), "wadah": src.get("display_name"), "wadah_tipe": src.get("type"),
                       "penulis": [a["author"]["display_name"] for a in w.get("authorships", [])],
                       "pmid": (w.get("ids") or {}).get("pmid"), "pmcid": (w.get("ids") or {}).get("pmcid"),
                       "oa": (w.get("open_access") or {}).get("oa_url"), "sitasi": w.get("cited_by_count"),
                       "ditarik": w.get("is_retracted"), "bahasa": w.get("language"),
                       "abstrak": abstrak(w.get("abstract_inverted_index"))}
                f.write(json.dumps(rec, ensure_ascii=False) + "\n"); n += 1
            total = d["meta"]["count"]; hal += 1
            if not d["results"]: break
    print(f"{out}: {n} dari total {total}")

if __name__ == "__main__":
    ambil(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
