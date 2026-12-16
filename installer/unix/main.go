package main

import (
	"archive/zip"
	"fmt"
	"io"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
)

const baseURL = "https://github.com/diogoparadox15-prog/TaVivo/releases/latest/download/"

func main() {
	fmt.Println("============================================================================")
	fmt.Println("  👍 TaVivo v3.0 — Instalador Automático (" + runtime.GOOS + "/" + runtime.GOARCH + ")")
	fmt.Println("  Motor Qwen3-VL-4B (Sem Censura) + 270 Manuais + 100% Offline")
	fmt.Println("============================================================================")
	fmt.Println()

	home, err := os.UserHomeDir()
	if err != nil {
		fatalf("Erro ao detectar pasta do usuário: %v", err)
	}
	targetDir := filepath.Join(home, "TaVivo")
	tmpDir := filepath.Join(targetDir, "_install_tmp")
	modelsDir := filepath.Join(targetDir, "models")

	mustMkdir(targetDir)
	mustMkdir(tmpDir)
	mustMkdir(modelsDir)

	runtimeZip := "TaVivo_Runtime_Linux.zip"
	starter := "tavivo_linux.sh"
	if runtime.GOOS == "darwin" {
		runtimeZip = "TaVivo_Runtime_macOS.zip"
		starter = "tavivo_mac.sh"
	}

	download(baseURL+"TaVivo_Core_v3.0.zip", filepath.Join(tmpDir, "core.zip"), "1/5 Baixando biblioteca (270 manuais) e interface")
	download(baseURL+runtimeZip, filepath.Join(tmpDir, "runtime.zip"), "2/5 Baixando motor llama-server")
	download(baseURL+"TaVivo_Model_Qwen3VL4B_mmproj.gguf", filepath.Join(modelsDir, "Qwen3-VL-4B-Instruct-abliterated.mmproj-Q8_0.gguf"), "3/5 Baixando projetor visual (433 MB)")
	download(baseURL+"TaVivo_Model_Qwen3VL4B.part1", filepath.Join(tmpDir, "model.part1"), "4/5 Baixando modelo Qwen3-VL-4B (Parte 1/2)")
	download(baseURL+"TaVivo_Model_Qwen3VL4B.part2", filepath.Join(tmpDir, "model.part2"), "5/5 Baixando modelo Qwen3-VL-4B (Parte 2/2)")

	fmt.Println("\nExtraindo arquivos...")
	if err := unzip(filepath.Join(tmpDir, "core.zip"), targetDir); err != nil {
		fatalf("Erro ao extrair core.zip: %v", err)
	}
	if err := unzip(filepath.Join(tmpDir, "runtime.zip"), targetDir); err != nil {
		fatalf("Erro ao extrair runtime.zip: %v", err)
	}

	fmt.Println("Montando modelo Qwen3-VL-4B completo...")
	finalModel := filepath.Join(modelsDir, "Qwen3-VL-4B-Instruct-abliterated.Q4_K_M.gguf")
	joinFiles(finalModel, filepath.Join(tmpDir, "model.part1"), filepath.Join(tmpDir, "model.part2"))
	_ = os.RemoveAll(tmpDir)

	_ = os.Chmod(filepath.Join(targetDir, starter), 0755)
	_ = os.Chmod(filepath.Join(targetDir, "bin", "llama-server"), 0755)

	if runtime.GOOS == "darwin" {
		_ = exec.Command("xattr", "-cr", targetDir).Run()
		createMacApp(home, targetDir, starter)
	} else {
		createLinuxDesktop(home, targetDir, starter)
	}

	fmt.Println("\n✅ TaVivo v3.0 instalado com sucesso em:", targetDir)
	fmt.Println("Iniciando o TaVivo agora...")
	cmd := exec.Command(filepath.Join(targetDir, starter))
	cmd.Dir = targetDir
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	cmd.Stdin = os.Stdin
	if err := cmd.Run(); err != nil {
		fmt.Println("Para abrir depois, execute:", filepath.Join(targetDir, starter))
	}
}

func mustMkdir(p string) {
	if err := os.MkdirAll(p, 0755); err != nil {
		fatalf("Erro ao criar pasta %s: %v", p, err)
	}
}

func download(url, dest, label string) {
	fmt.Printf("[%s]...\n", label)
	req, _ := http.NewRequest("GET", url, nil)
	req.Header.Set("User-Agent", "TaVivo-Installer/3.0")
	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		fatalf("Erro ao baixar %s: %v", url, err)
	}
	defer resp.Body.Close()
	if resp.StatusCode != 200 {
		fatalf("Erro HTTP %d ao baixar %s", resp.StatusCode, url)
	}
	out, err := os.Create(dest)
	if err != nil {
		fatalf("Erro ao criar %s: %v", dest, err)
	}
	defer out.Close()

	buf := make([]byte, 1024*1024)
	var total int64
	lastMB := int64(-1)
	for {
		n, rerr := resp.Body.Read(buf)
		if n > 0 {
			if _, werr := out.Write(buf[:n]); werr != nil {
				fatalf("Erro ao gravar %s: %v", dest, werr)
			}
			total += int64(n)
			mb := total / (1024 * 1024)
			if mb != lastMB && mb%25 == 0 {
				if resp.ContentLength > 0 {
					pct := float64(total) * 100.0 / float64(resp.ContentLength)
					fmt.Printf("  -> %d MB / %d MB (%.0f%%)\n", mb, resp.ContentLength/(1024*1024), pct)
				} else {
					fmt.Printf("  -> %d MB\n", mb)
				}
				lastMB = mb
			}
		}
		if rerr == io.EOF {
			break
		}
		if rerr != nil {
			fatalf("Erro durante download: %v", rerr)
		}
	}
}

func unzip(src, dest string) error {
	r, err := zip.OpenReader(src)
	if err != nil {
		return err
	}
	defer r.Close()
	for _, f := range r.File {
		rel := strings.TrimPrefix(f.Name, "TaVivo_Emergency_Kit/")
		if rel == "" {
			continue
		}
		outPath := filepath.Join(dest, filepath.FromSlash(rel))
		if f.FileInfo().IsDir() {
			_ = os.MkdirAll(outPath, 0755)
			continue
		}
		_ = os.MkdirAll(filepath.Dir(outPath), 0755)
		rc, err := f.Open()
		if err != nil {
			return err
		}
		mode := f.Mode()
		if mode == 0 {
			mode = 0644
		}
		out, err := os.OpenFile(outPath, os.O_CREATE|os.O_WRONLY|os.O_TRUNC, mode)
		if err != nil {
			rc.Close()
			return err
		}
		_, err = io.Copy(out, rc)
		out.Close()
		rc.Close()
		if err != nil {
			return err
		}
	}
	return nil
}

func joinFiles(dest, p1, p2 string) {
	out, err := os.Create(dest)
	if err != nil {
		fatalf("Erro ao criar modelo final: %v", err)
	}
	defer out.Close()
	for _, p := range []string{p1, p2} {
		in, err := os.Open(p)
		if err != nil {
			fatalf("Erro ao abrir parte %s: %v", p, err)
		}
		if _, err := io.Copy(out, in); err != nil {
			in.Close()
			fatalf("Erro ao montar modelo: %v", err)
		}
		in.Close()
	}
}

func createLinuxDesktop(home, targetDir, starter string) {
	appsDir := filepath.Join(home, ".local", "share", "applications")
	_ = os.MkdirAll(appsDir, 0755)
	entry := fmt.Sprintf("[Desktop Entry]\nType=Application\nName=TaVivo Offline\nComment=I.A. de Sobrevivência 100%% Offline\nExec=%s\nPath=%s\nTerminal=true\nCategories=Utility;\n", filepath.Join(targetDir, starter), targetDir)
	_ = os.WriteFile(filepath.Join(appsDir, "tavivo.desktop"), []byte(entry), 0755)
}

func createMacApp(home, targetDir, starter string) {
	desktopCmd := filepath.Join(home, "Desktop", "TaVivo Offline.command")
	script := fmt.Sprintf("#!/usr/bin/env bash\ncd %q && ./%s\n", targetDir, starter)
	_ = os.WriteFile(desktopCmd, []byte(script), 0755)
}

func fatalf(format string, args ...any) {
	fmt.Fprintf(os.Stderr, "\n[ERRO] "+format+"\n", args...)
	os.Exit(1)
}
