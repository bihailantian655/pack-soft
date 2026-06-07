// src-tauri/src/main.rs
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use std::fs;
use std::process::Command;
use tauri::command;

// 列出当前目录所有 .bat 文件
#[command]
fn list_bat_files() -> Vec<String> {
    let mut bats = Vec::new();
    if let Ok(entries) = fs::read_dir(".") {
        for entry in entries.flatten() {
            let path = entry.path();
            if path.is_file() && path.extension().unwrap_or_default() == "bat" {
                if let Some(name) = path.file_name().and_then(|s| s.to_str()) {
                    bats.push(name.to_string());
                }
            }
        }
    }
    bats
}

// 读取文件内容
#[command]
fn read_file(path: &str) -> Result<String, String> {
    fs::read_to_string(path).map_err(|e| e.to_string())
}

// 保存文件内容
#[command]
fn write_file(path: &str, content: &str) -> Result<(), String> {
    fs::write(path, content).map_err(|e| e.to_string())
}

// 运行 BAT（新开 CMD）
#[command]
fn run_bat(path: &str) -> Result<(), String> {
    Command::new("cmd")
        .args(["/c", "start", "cmd", "/k", path])
        .spawn()
        .map_err(|e| e.to_string())?;
    Ok(())
}

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![
            list_bat_files,
            read_file,
            write_file,
            run_bat
        ])
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}