using System;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Net;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace TaVivoInstaller
{
    public class InstallerForm : Form
    {
        private TextBox pathBox;
        private Button browseBtn;
        private Button installBtn;
        private ProgressBar progressBar;
        private Label statusLabel;
        private CheckBox shortcutCheck;
        private bool isInstalling = false;

        private const string BaseUrl = "https://github.com/diogoparadox15-prog/TaVivo/releases/latest/download/";

        public InstallerForm()
        {
            ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12 | (SecurityProtocolType)3072;

            Text = "Instalador TaVivo v3.0 — I.A. de Sobrevivência Offline";
            Size = new Size(560, 360);
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            StartPosition = FormStartPosition.CenterScreen;
            BackColor = Color.FromArgb(21, 32, 43);
            ForeColor = Color.FromArgb(239, 243, 244);
            Font = new Font("Segoe UI", 9.5f);

            var title = new Label
            {
                Text = "👍 TaVivo v3.0 — Instalador Windows",
                Font = new Font("Segoe UI", 15f, FontStyle.Bold),
                ForeColor = Color.FromArgb(29, 155, 240),
                Location = new Point(24, 18),
                AutoSize = true
            };

            var subtitle = new Label
            {
                Text = "Motor Qwen3-VL-4B (Sem Censura) + 270 Manuais Offline + Checklist Interativo.\nO instalador baixa os componentes necessários uma única vez (~3,1 GB) e prepara tudo automaticamente.",
                ForeColor = Color.FromArgb(139, 152, 165),
                Location = new Point(24, 52),
                Size = new Size(500, 42)
            };

            var pathLbl = new Label
            {
                Text = "Pasta de instalação:",
                Location = new Point(24, 108),
                AutoSize = true
            };

            string defaultDir = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                "TaVivo"
            );

            pathBox = new TextBox
            {
                Text = defaultDir,
                Location = new Point(24, 130),
                Size = new Size(405, 26),
                BackColor = Color.FromArgb(25, 39, 52),
                ForeColor = Color.White,
                BorderStyle = BorderStyle.FixedSingle
            };

            browseBtn = new Button
            {
                Text = "Procurar...",
                Location = new Point(436, 129),
                Size = new Size(88, 28),
                FlatStyle = FlatStyle.Flat,
                BackColor = Color.FromArgb(30, 47, 63),
                ForeColor = Color.White
            };
            browseBtn.Click += (s, e) =>
            {
                using (var dlg = new FolderBrowserDialog())
                {
                    dlg.SelectedPath = pathBox.Text;
                    if (dlg.ShowDialog() == DialogResult.OK)
                        pathBox.Text = Path.Combine(dlg.SelectedPath, "TaVivo");
                }
            };

            shortcutCheck = new CheckBox
            {
                Text = "Criar atalho do TaVivo na Área de Trabalho e Menu Iniciar",
                Checked = true,
                Location = new Point(24, 168),
                AutoSize = true
            };

            statusLabel = new Label
            {
                Text = "Pronto para instalar. Clique em 'Instalar TaVivo' para começar.",
                Location = new Point(24, 204),
                Size = new Size(500, 22),
                ForeColor = Color.FromArgb(200, 210, 220)
            };

            progressBar = new ProgressBar
            {
                Location = new Point(24, 230),
                Size = new Size(500, 22),
                Minimum = 0,
                Maximum = 100
            };

            installBtn = new Button
            {
                Text = "Instalar TaVivo",
                Location = new Point(354, 268),
                Size = new Size(170, 38),
                FlatStyle = FlatStyle.Flat,
                BackColor = Color.FromArgb(29, 155, 240),
                ForeColor = Color.White,
                Font = new Font("Segoe UI", 10f, FontStyle.Bold)
            };
            installBtn.Click += async (s, e) => await StartInstallAsync();

            Controls.AddRange(new Control[] { title, subtitle, pathLbl, pathBox, browseBtn, shortcutCheck, statusLabel, progressBar, installBtn });
        }

        private void SetStatus(string msg, int pct)
        {
            if (InvokeRequired)
            {
                Invoke(new Action(() => SetStatus(msg, pct)));
                return;
            }
            statusLabel.Text = msg;
            progressBar.Value = Math.Max(0, Math.Min(100, pct));
        }

        private async Task StartInstallAsync()
        {
            if (isInstalling) return;
            isInstalling = true;
            installBtn.Enabled = false;
            browseBtn.Enabled = false;
            pathBox.Enabled = false;

            string targetDir = pathBox.Text.Trim();
            string tempDir = Path.Combine(targetDir, "_install_tmp");
            string modelsDir = Path.Combine(targetDir, "models");

            try
            {
                Directory.CreateDirectory(targetDir);
                Directory.CreateDirectory(tempDir);
                Directory.CreateDirectory(modelsDir);

                await DownloadFileAsync(BaseUrl + "TaVivo_Core_v3.0.zip", Path.Combine(tempDir, "core.zip"), "Baixando biblioteca (270 manuais) e interface...", 0, 8);
                await DownloadFileAsync(BaseUrl + "TaVivo_Runtime_Windows.zip", Path.Combine(tempDir, "runtime.zip"), "Baixando motor llama-server e Python portátil...", 8, 18);
                await DownloadFileAsync(BaseUrl + "TaVivo.exe", Path.Combine(targetDir, "TaVivo.exe"), "Baixando executável TaVivo.exe...", 18, 20);
                await DownloadFileAsync(BaseUrl + "TaVivo_Model_Qwen3VL4B_mmproj.gguf", Path.Combine(modelsDir, "Qwen3-VL-4B-Instruct-abliterated.mmproj-Q8_0.gguf"), "Baixando projetor visual (433 MB)...", 20, 35);
                await DownloadFileAsync(BaseUrl + "TaVivo_Model_Qwen3VL4B.part1", Path.Combine(tempDir, "model.part1"), "Baixando modelo Qwen3-VL-4B (Parte 1/2)...", 35, 65);
                await DownloadFileAsync(BaseUrl + "TaVivo_Model_Qwen3VL4B.part2", Path.Combine(tempDir, "model.part2"), "Baixando modelo Qwen3-VL-4B (Parte 2/2)...", 65, 92);

                SetStatus("Extraindo arquivos do TaVivo...", 93);
                await Task.Run(() =>
                {
                    ExtractOverwrite(Path.Combine(tempDir, "core.zip"), targetDir);
                    ExtractOverwrite(Path.Combine(tempDir, "runtime.zip"), targetDir);
                });

                SetStatus("Montando modelo Qwen3-VL-4B completo...", 96);
                string finalModel = Path.Combine(modelsDir, "Qwen3-VL-4B-Instruct-abliterated.Q4_K_M.gguf");
                await Task.Run(() =>
                {
                    using (var outStream = File.Create(finalModel))
                    {
                        using (var p1 = File.OpenRead(Path.Combine(tempDir, "model.part1"))) p1.CopyTo(outStream);
                        using (var p2 = File.OpenRead(Path.Combine(tempDir, "model.part2"))) p2.CopyTo(outStream);
                    }
                    try { Directory.Delete(tempDir, true); } catch { }
                });

                if (shortcutCheck.Checked)
                {
                    SetStatus("Criando atalhos...", 99);
                    string exePath = Path.Combine(targetDir, "TaVivo.exe");
                    CreateShortcut(Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory), "TaVivo Offline.lnk"), exePath, targetDir);
                    string startMenu = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.StartMenu), "Programs", "TaVivo Offline.lnk");
                    CreateShortcut(startMenu, exePath, targetDir);
                }

                SetStatus("Instalação concluída! Tudo pronto 100% offline.", 100);
                var res = MessageBox.Show(
                    "TaVivo v3.0 instalado com sucesso em:\n" + targetDir + "\n\nDeseja abrir o TaVivo agora?",
                    "TaVivo Instalado",
                    MessageBoxButtons.YesNo,
                    MessageBoxIcon.Information
                );
                if (res == DialogResult.Yes)
                {
                    Process.Start(new ProcessStartInfo(Path.Combine(targetDir, "TaVivo.exe")) { WorkingDirectory = targetDir });
                }
                Close();
            }
            catch (Exception ex)
            {
                MessageBox.Show("Erro durante a instalação:\n" + ex.Message, "Erro TaVivo", MessageBoxButtons.OK, MessageBoxIcon.Error);
                installBtn.Enabled = true;
                browseBtn.Enabled = true;
                pathBox.Enabled = true;
                isInstalling = false;
                SetStatus("Falha na instalação. Verifique a conexão e tente novamente.", 0);
            }
        }

        private async Task DownloadFileAsync(string url, string dest, string label, int pctStart, int pctEnd)
        {
            using (var wc = new WebClient())
            {
                wc.Headers.Add("User-Agent", "TaVivo-Installer/3.0");
                wc.DownloadProgressChanged += (s, e) =>
                {
                    int pct = pctStart + (int)((pctEnd - pctStart) * (e.ProgressPercentage / 100.0));
                    double mbDone = e.BytesReceived / (1024.0 * 1024.0);
                    double mbTotal = e.TotalBytesToReceive > 0 ? e.TotalBytesToReceive / (1024.0 * 1024.0) : 0;
                    string extra = mbTotal > 0 ? string.Format(" ({0:F0}/{1:F0} MB)", mbDone, mbTotal) : string.Format(" ({0:F0} MB)", mbDone);
                    SetStatus(label + extra, pct);
                };
                await wc.DownloadFileTaskAsync(new Uri(url), dest);
            }
        }

        private static void ExtractOverwrite(string zipPath, string destDir)
        {
            using (var archive = ZipFile.OpenRead(zipPath))
            {
                foreach (var entry in archive.Entries)
                {
                    string rel = entry.FullName;
                    if (rel.StartsWith("TaVivo_Emergency_Kit/"))
                        rel = rel.Substring("TaVivo_Emergency_Kit/".Length);
                    if (string.IsNullOrEmpty(rel)) continue;
                    string outPath = Path.Combine(destDir, rel.Replace('/', Path.DirectorySeparatorChar));
                    if (entry.FullName.EndsWith("/"))
                    {
                        Directory.CreateDirectory(outPath);
                    }
                    else
                    {
                        Directory.CreateDirectory(Path.GetDirectoryName(outPath));
                        entry.ExtractToFile(outPath, true);
                    }
                }
            }
        }

        private static void CreateShortcut(string shortcutPath, string targetPath, string workingDir)
        {
            try
            {
                string ps = "$s=(New-Object -COM WScript.Shell).CreateShortcut('" + shortcutPath.Replace("'", "''") + "');" +
                            "$s.TargetPath='" + targetPath.Replace("'", "''") + "';" +
                            "$s.WorkingDirectory='" + workingDir.Replace("'", "''") + "';" +
                            "$s.Description='TaVivo - I.A. de Sobrevivência Offline';" +
                            "$s.Save();";
                var psi = new ProcessStartInfo("powershell.exe", "-NoProfile -ExecutionPolicy Bypass -Command \"" + ps + "\"")
                {
                    CreateNoWindow = true,
                    UseShellExecute = false
                };
                var p = Process.Start(psi);
                if (p != null) p.WaitForExit(5000);
            }
            catch { }
        }

        [STAThread]
        public static void Main()
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new InstallerForm());
        }
    }
}
