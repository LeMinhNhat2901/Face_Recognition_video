param(
    [string]$Scene = "all",
    [string]$Device = "cuda",
    [string]$Preset = "adam_slow",
    [int]$MaxChars = 260,
    [int]$PauseMs = 250,
    [double]$Tempo = 1.0,
    [double]$NormalizePeak = 0.90,
    [string]$VoicePrompt = ""
)

$ErrorActionPreference = "Stop"

$SceneScripts = @{
    "s00" = "tts/scripts/s00_hook.txt"
    "s01" = "tts/scripts/s01_why_iris.txt"
    "s02" = "tts/scripts/s02_segmentation.txt"
    "s03" = "tts/scripts/s03_normalization_mask.txt"
    "s04" = "tts/scripts/s04_gabor_iriscode.txt"
    "s05" = "tts/scripts/s05_matching_hamming.txt"
    "s06" = "tts/scripts/s06_probability.txt"
    "s07" = "tts/scripts/s07_outro.txt"
}

if ($Scene -eq "all") {
    $InputPath = "tts/scripts"
    $Glob = "s*.txt"
} else {
    if (-not $SceneScripts.ContainsKey($Scene)) {
        throw "Unknown scene '$Scene'. Use one of: all, s00, s01, s02, s03, s04, s05, s06, s07."
    }
    $InputPath = $SceneScripts[$Scene]
    $Glob = "*.txt"
}

$argsList = @(
    "scripts/generate_chatterbox_tts.py",
    "--input", $InputPath,
    "--glob", $Glob,
    "--output-dir", "tts/outputs",
    "--device", $Device,
    "--preset", $Preset,
    "--max-chars", "$MaxChars",
    "--pause-ms", "$PauseMs",
    "--tempo", "$Tempo",
    "--normalize-peak", "$NormalizePeak",
    "--overwrite"
)

if ($VoicePrompt -ne "") {
    $argsList += @("--voice-prompt", $VoicePrompt)
}

Write-Host "Generating scene voiceover: $Scene from $InputPath" -ForegroundColor Cyan
python @argsList

