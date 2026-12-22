#!/usr/bin/env python3
"""Compile master redline/clean PDFs and standalone xr-hyper per-chapter PDFs."""
import os, re, shutil, subprocess, sys

WS = os.path.dirname(os.path.abspath(__file__))
PDFLATEX = shutil.which("pdflatex") or "/Library/TeX/texbin/pdflatex"

CHAPTER_JOBS = [
    ("01_Ch01_Abstract_and_Introduction", 0, False, ["chapters/00_title_abstract_notoc", "chapters/ch01_introduction"]),
    ("02_Ch02_Summary_of_results", 1, False, ["chapters/ch02_summary"]),
    ("03_Ch03_Review_of_holomorphic_twist", 2, False, ["chapters/ch03_holomorphic_twist"]),
    ("04_Ch04_Classification_of_Qn_graphs", 3, False, ["chapters/ch04_graph_classification"]),
    ("05_Ch05_Fan_kernels", 4, False, ["chapters/ch05_fan_kernels"]),
    ("06_Ch06_Quantum_multiplication_and_BPS_ring", 5, False, ["chapters/ch06_quantum_product"]),
    ("07_Ch07_Spiders_and_product_forests", 6, False, ["chapters/ch07_spiders_forests"]),
    ("08_Ch08_Quantum_supercharges_N4_SYM", 7, False, ["chapters/ch08_n4_supercharges"]),
    ("09_Ch09_Multi_graviton_completions_and_obstructions", 8, False, ["chapters/ch09_completions_fortuity"]),
    ("10_Ch10_Quantum_BPS_ring_algebra_and_quantum_fortuity", 9, False, ["chapters/ch10_quantum_fortuity_ring"]),
    ("11_Ch11_Glueball_powers_and_exceptional_groups", 10, False, ["chapters/ch10_glueball_exceptional"]),
    ("12_Ch12_Discussion_and_Acknowledgments", 11, False, ["chapters/ch11_discussion"]),
    ("13_AppA_Notation", 0, True, ["chapters/appA_notation"]),
    ("14_AppB_Twisted_complex_and_physical_Q_cohomology", 1, True, ["chapters/appB_twisted_cohomology"]),
    ("15_AppC_Spanning_tree_solution", 2, True, ["chapters/appC_spanning_tree"]),
    ("16_AppD_Covariant_derivatives_in_superpotential", 3, True, ["chapters/appD_covariant_derivatives"]),
    ("17_AppE_Sourced_star_triangle_and_wheel_periods", 4, True, ["chapters/appE_sourced_star_wheels"]),
    ("18_AppF_Symmetry_charges_of_N4_SYM", 5, True, ["chapters/appF_n4_symmetries"]),
    ("19_Appendices_A_to_F_and_References", 0, True, [
        "chapters/appA_notation",
        "chapters/appB_twisted_cohomology",
        "chapters/appC_spanning_tree",
        "chapters/appD_covariant_derivatives",
        "chapters/appE_sourced_star_wheels",
        "chapters/appF_n4_symmetries",
        "chapters/99_bibliography",
    ]),
]

def run_tex(texfile, cwd, passes=2):
    for _ in range(passes):
        res = subprocess.run(
            [PDFLATEX, "-interaction=nonstopmode", "-halt-on-error", texfile],
            cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
        )
        if res.returncode != 0:
            print(f"ERROR compiling {texfile}:")
            print("\n".join(res.stdout.splitlines()[-45:]))
            sys.exit(1)

def audit_log(logfile):
    txt = open(logfile, errors="replace").read()
    errs = re.findall(r'^!.*', txt, re.M)
    undef = [l for l in re.findall(r'LaTeX Warning:.*undefined.*', txt)
             if "Hyper reference" not in l]
    mult = re.findall(r'LaTeX Warning: Label .* multiply defined.*', txt)
    oh = re.findall(r'Overfull \\hbox.*', txt)
    ov = re.findall(r'Overfull \\vbox.*', txt)
    return errs, undef, mult, oh, ov

def main():
    os.chdir(WS)
    # Create notoc variant of title+abstract for standalone Chapter 1 PDF
    ta = open("chapters/00_title_abstract.tex").read()
    ta_notoc = re.sub(r'\{\\small\\setcounter\{tocdepth\}\{2\}\\tableofcontents\}\s*\\bigskip', '', ta)
    open("chapters/00_title_abstract_notoc.tex", "w").write(ta_notoc)

    print("1) Compiling main_redline.tex (3 passes for TOC + refs)...")
    run_tex("main_redline.tex", WS, passes=3)
    errs, undef, mult, oh, ov = audit_log("main_redline.log")
    print(f"   main_redline.pdf -> errors={len(errs)}, undef={len(undef)}, mult={len(mult)}, overfull_hbox={len(oh)}, overfull_vbox={len(ov)}")
    for x in undef[:10]: print("   UNDEF:", x)
    for x in mult[:10]: print("   MULT:", x)
    for x in oh[:15]: print("   OHBOX:", x)

    print("2) Compiling main_clean.tex (3 passes)...")
    run_tex("main_clean.tex", WS, passes=3)
    c_errs, c_undef, c_mult, c_oh, c_ov = audit_log("main_clean.log")
    print(f"   main_clean.pdf -> errors={len(c_errs)}, undef={len(c_undef)}, mult={len(c_mult)}, overfull_hbox={len(c_oh)}, overfull_vbox={len(c_ov)}")
    for x in c_oh[:15]: print("   CLEAN_OHBOX:", x)

    # Remove stale standalone PDFs/aux before rebuilding
    for folder in ("pdf_chapters", "standalone"):
        os.makedirs(folder, exist_ok=True)
        for fn in os.listdir(folder):
            if fn.endswith((".pdf", ".aux")):
                os.remove(os.path.join(folder, fn))

    # Extract \bibcite lines from main_redline.aux so standalone chapters resolve \cite numbers without repeating bibliography
    aux_lines = open("main_redline.aux").readlines()
    bibcites = [l for l in aux_lines if l.startswith("\\bibcite{")]
    open("bibcites.aux", "w").writelines(bibcites)

    # Extract filtered external aux without duplicate internal labels for each standalone job
    print("3) Compiling standalone per-chapter redlined PDFs...")
    for job_name, sec_before, is_app, inputs in CHAPTER_JOBS:
        # Collect labels defined inside this job's input files so xr-hyper doesn't multiply-define them
        local_labels = set()
        has_bib = any("99_bibliography" in inp for inp in inputs)
        for inp in inputs:
            t = open(inp + ".tex").read()
            local_labels.update(re.findall(r'\\label\{([^}]+)\}', t))
            local_labels.update(re.findall(r'\\rthm\{(?:[^{}]|\{[^{}]*\})*\}\{([^}]+)\}', t))

        ext_aux_name = f"standalone/{job_name}_ext.aux"
        filtered_aux = []
        for l in aux_lines:
            if l.startswith("\\newlabel{"):
                m = re.match(r'\\newlabel\{([^}]+)\}', l)
                if m and (m.group(1) in local_labels or m.group(1).replace("tocindent-", "").isdigit()):
                    continue
            if l.startswith(("\\bibcite{", "\\@writefile{", "\\gdef \\LT@")):
                continue
            filtered_aux.append(l)
        open(ext_aux_name, "w").writelines(filtered_aux)

        drv_lines = [
            "\\input{preamble}\n",
            "\\redlinetrue\n",
            f"\\externaldocument{{{ext_aux_name[:-4]}}}[../main_redline.pdf]\n",
        ]
        if not has_bib:
            drv_lines.append("\\AtBeginDocument{\\makeatletter\\input{bibcites.aux}\\makeatother}\n")
        if not any("00_title_abstract" in inp for inp in inputs):
            drv_lines.append("\\begin{document}\n")
        if is_app:
            drv_lines.append("\\appendix\n")
        if sec_before > 0:
            drv_lines.append(f"\\setcounter{{section}}{{{sec_before}}}\n")
        for inp in inputs:
            drv_lines.append(f"\\input{{{inp}}}\n")
        drv_lines.append("\\end{document}\n")

        drv_tex = f"standalone_{job_name}.tex"
        open(drv_tex, "w").writelines(drv_lines)
        run_tex(drv_tex, WS, passes=2)
        e, u, m, h, v = audit_log(f"standalone_{job_name}.log")
        shutil.copy2(f"standalone_{job_name}.pdf", f"pdf_chapters/{job_name}.pdf")
        print(f"   [OK] pdf_chapters/{job_name}.pdf (undef={len(u)}, mult={len(m)}, ohbox={len(h)})")
        if u:
            for item in u[:5]: print("        ->", item)
        for ext in (".tex", ".aux", ".log", ".out", ".pdf", ".toc"):
            p = f"standalone_{job_name}{ext}"
            if os.path.exists(p):
                os.remove(p)

if __name__ == "__main__":
    main()
    try:
        from link_chapters import link_chapters
    except ImportError:
        print("Install PyMuPDF and run python3 link_chapters.py to link back to the bibliography.")
    else:
        link_chapters("pdf_chapters", "main_redline.pdf")
