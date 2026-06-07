// src-tauri/src/main.rs
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use std::fs;
use std::process::Command;
use tauri::command;

// 列出指定目录中的 .bat 和 .py 文件
#[command]
fn list_scripts(path: &str) -> Vec<String> {
    let mut scripts = Vec::new();
    
    // 读取目录
    let entries = match fs::read_dir(path) {
        Ok(entries) => entries,
        Err(_) => return scripts,
    };
    
    for entry in entries.flatten() {
        let path = entry.path();
        if path.is_file() {
            // 支持 .bat 和 .py 文件
            if let Some(ext) = path.extension().and_then(|s| s.to_str()) {
                if ext == "bat" || ext == "py" {
                    if let Some(name) = path.file_name().and_then(|s| s.to_str()) {
                        scripts.push(name.to_string());
                    }
                }
            }
        }
    }
    
    scripts.sort();
    scripts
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

// 运行 BAT 脚本
#[command]
fn run_bat(path: &str) -> Result<(), String> {
    Command::new("cmd")
        .args(["/c", "start", "cmd", "/k", path])
        .spawn()
        .map_err(|e| e.to_string())?;
    Ok(())
}

// 运行 Python 脚本
#[command]
fn run_python(path: &str) -> Result<(), String> {
    Command::new("cmd")
        .args(["/c", "start", "cmd", "/k", "python", path])
        .spawn()
        .map_err(|e| e.to_string())?;
    Ok(())
}

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![
            list_scripts,
            read_file,
            write_file,
            run_bat,
            run_python
        ])
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
