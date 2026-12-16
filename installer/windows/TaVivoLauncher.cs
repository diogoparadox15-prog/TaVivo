using System;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Net;
using System.Threading;
using System.Windows.Forms;

namespace TaVivoLauncher
{
    public class LauncherForm : Form
    {
        private Process llamaProc;
        private Process webProc;
        private Label statusLbl;
        private const int WebPort = 9876;
        private const int LlamaPort = 9931;

        public LauncherForm()
        {
            Text = "TaVivo v3.0 — I.A. Offline Ativa";
            Size = new Size(400, 195);
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            StartPosition = FormStartPosition.CenterScreen;
            BackColor = Color.FromArgb(21, 32, 43);
            ForeColor = Color.FromArgb(239, 243, 244);
            Font = new Font("Segoe UI", 9.5f);

            var title = new Label
            {
                Text = "👍 TaVivo Offline em Execução",
                Font = new Font("Segoe UI", 12.5f, FontStyle.Bold),
                ForeColor = Color.FromArgb(0, 186, 124),
                Location = new Point(20, 16),
                AutoSize = true
            };

            statusLbl = new Label
            {
                Text = "Iniciando motor Qwen3-VL-4B e servidor local...",
                Location = new Point(20, 48),
                Size = new Size(345, 36),
                ForeColor = Color.FromArgb(160, 175, 190)
            };

            var openBtn = new Button
            {
                Text = "Abrir Chat TaVivo",
                Location = new Point(20, 102),
                Size = new Size(165, 36),
                FlatStyle = FlatStyle.Flat,
                BackColor = Color.FromArgb(29, 155, 240),
                ForeColor = Color.White,
                Font = new Font("Segoe UI", 9.5f, FontStyle.Bold)
            };
            openBtn.Click += (s, e) => Process.Start(new ProcessStartInfo("http://127.0.0.1:" + WebPort) { UseShellExecute = true });

            var stopBtn = new Button
            {
                Text = "Encerrar TaVivo",
                Location = new Point(198, 102),
                Size = new Size(165, 36),
                FlatStyle = FlatStyle.Flat,
                BackColor = Color.FromArgb(180, 35, 45),
                ForeColor = Color.White,
                Font = new Font("Segoe UI", 9.5f, FontStyle.Bold)
            };
            stopBtn.Click += (s, e) => Close();

            Controls.AddRange(new Control[] { title, statusLbl, openBtn, stopBtn });
            Load += (s, e) => StartServices();
            FormClosing += (s, e) => StopServices();
        }

        private void StartServices()
        {
            string root = AppDomain.CurrentDomain.BaseDirectory;
            string pyExe = File.Exists(Path.Combine(root, "python", "python.exe"))
                ? Path.Combine(root, "python", "python.exe")
                : "python";
            string llamaBin = Path.Combine(root, "bin", "llama-server.exe");
            string modelPath = Path.Combine(root, "models", "Qwen3-VL-4B-Instruct-abliterated.Q4_K_M.gguf");
            string mmprojPath = Path.Combine(root, "models", "Qwen3-VL-4B-Instruct-abliterated.mmproj-Q8_0.gguf");

            string hwArgs = "-c 4096 -np 1";
            try
            {
                if (File.Exists(Path.Combine(root, "tavivo_bench.py")))
                {
                    var bp = new ProcessStartInfo(pyExe, "tavivo_bench.py --args")
                    {
                        WorkingDirectory = root,
                        RedirectStandardOutput = true,
                        UseShellExecute = false,
                        CreateNoWindow = true
                    };
                    using (var p = Process.Start(bp))
                    {
                        string outStr = p.StandardOutput.ReadToEnd().Trim();
                        p.WaitForExit(10000);
                        if (!string.IsNullOrEmpty(outStr)) hwArgs = outStr;
                    }
                }
            }
            catch { }

            if (File.Exists(llamaBin) && File.Exists(modelPath))
            {
                string mmArg = File.Exists(mmprojPath) ? string.Format("--mmproj \"{0}\" ", mmprojPath) : "";
                var lsi = new ProcessStartInfo(llamaBin, string.Format("-m \"{0}\" {1}--host 127.0.0.1 --port {2} {3}", modelPath, mmArg, LlamaPort, hwArgs))
                {
                    WorkingDirectory = root,
                    UseShellExecute = false,
                    CreateNoWindow = true
                };
                lsi.EnvironmentVariables["PATH"] = Path.Combine(root, "bin") + ";" + Environment.GetEnvironmentVariable("PATH");
                lsi.EnvironmentVariables["NO_PROXY"] = "127.0.0.1,localhost";
                llamaProc = Process.Start(lsi);
            }

            var wsi = new ProcessStartInfo(pyExe, "servidor_tavivo.py")
            {
                WorkingDirectory = root,
                UseShellExecute = false,
                CreateNoWindow = true
            };
            wsi.EnvironmentVariables["TAVIVO_LLAMA_PORT"] = LlamaPort.ToString();
            wsi.EnvironmentVariables["TAVIVO_WEB_PORT"] = WebPort.ToString();
            wsi.EnvironmentVariables["NO_PROXY"] = "127.0.0.1,localhost";
            webProc = Process.Start(wsi);

            new Thread(() =>
            {
                for (int i = 0; i < 40; i++)
                {
                    try
                    {
                        using (var wc = new WebClient())
                        {
                            wc.Proxy = null;
                            wc.DownloadString("http://127.0.0.1:" + WebPort + "/api/status");
                            break;
                        }
                    }
                    catch { Thread.Sleep(400); }
                }
                BeginInvoke(new Action(() =>
                {
                    statusLbl.Text = "Ativo em http://127.0.0.1:" + WebPort + "\nFeche esta janela quando quiser encerrar.";
                    Process.Start(new ProcessStartInfo("http://127.0.0.1:" + WebPort) { UseShellExecute = true });
                }));
            }) { IsBackground = true }.Start();
        }

        private void StopServices()
        {
            try { if (webProc != null && !webProc.HasExited) webProc.Kill(); } catch { }
            try { if (llamaProc != null && !llamaProc.HasExited) llamaProc.Kill(); } catch { }
        }

        [STAThread]
        public static void Main()
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new LauncherForm());
        }
    }
}
