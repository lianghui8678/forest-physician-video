param([string]$file,[int]$ClickX=-1,[int]$ClickY=-1,[switch]$Double,[switch]$Screen)
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public static class EditorWindow {
 [StructLayout(LayoutKind.Sequential)] public struct Rect { public int L,T,R,B; }
 public delegate bool Callback(IntPtr h,IntPtr p);
 [DllImport("user32.dll")] public static extern bool EnumWindows(Callback cb,IntPtr p);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,out uint pid);
 [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h,System.Text.StringBuilder value,int size);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h,out Rect b);
 [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h,IntPtr dc,uint flags);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int command);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
 [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y);
 [DllImport("user32.dll")] public static extern void mouse_event(uint flags,uint dx,uint dy,uint data,UIntPtr extra);
 public sealed class Window { public IntPtr Handle; public int Width,Height,Left,Top; }
 public static Window[] For(uint pid) {
   var rows=new List<Window>();
   EnumWindows((h,p)=>{ uint owner; GetWindowThreadProcessId(h,out owner);
      if(owner!=pid||!IsWindowVisible(h))return true;
      var title=new System.Text.StringBuilder(256);
      GetWindowText(h,title,256);
      if(!title.ToString().Contains("剪映"))return true;
      Rect r; GetWindowRect(h,out r);
      rows.Add(new Window{Handle=h,Width=r.R-r.L,Height=r.B-r.T,Left=r.L,Top=r.T}); return true;
   },IntPtr.Zero);
   return rows.ToArray();
 }
}
'@
$visible=foreach($process in (Get-Process JianyingPro)){[EditorWindow]::For([uint32]$process.Id)}
$window=$visible | Sort-Object -Property @{e={$_.Width*$_.Height}} -Descending | Select-Object -First 1
if(-not $window){throw 'No visible editor window'}
if($window.Width -lt 500){
 [EditorWindow]::ShowWindow($window.Handle,9) | Out-Null
 Start-Sleep -Milliseconds 700
 $visible=foreach($process in (Get-Process JianyingPro)){[EditorWindow]::For([uint32]$process.Id)}
 $window=$visible | Sort-Object -Property @{e={$_.Width*$_.Height}} -Descending | Select-Object -First 1
}
if($Screen){ if(-not [EditorWindow]::SetForegroundWindow($window.Handle)){throw "Cannot focus target window; use host desktop tool"}; Start-Sleep -Milliseconds 400 }; if($ClickX -ge 0 -and $ClickY -ge 0){
 [EditorWindow]::SetForegroundWindow($window.Handle) | Out-Null
 [EditorWindow]::SetCursorPos(($window.Left+$ClickX),($window.Top+$ClickY)) | Out-Null
 [EditorWindow]::mouse_event(2,0,0,0,[UIntPtr]::Zero)
 [EditorWindow]::mouse_event(4,0,0,0,[UIntPtr]::Zero)
 if($Double){
  Start-Sleep -Milliseconds 90
  [EditorWindow]::mouse_event(2,0,0,0,[UIntPtr]::Zero)
  [EditorWindow]::mouse_event(4,0,0,0,[UIntPtr]::Zero)
 }
 Start-Sleep -Milliseconds 700
}
$bitmap=[Drawing.Bitmap]::new($window.Width,$window.Height)
$graphics=[Drawing.Graphics]::FromImage($bitmap)
$dc=$graphics.GetHdc()
try{$success=[EditorWindow]::PrintWindow($window.Handle,$dc,2)}finally{$graphics.ReleaseHdc($dc)}
try{
 if(-not $success){throw 'Capture failed'}
 $targetPath=if([IO.Path]::IsPathRooted($file)){[IO.Path]::GetFullPath($file)}else{Join-Path (Get-Location).Path $file}; [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($targetPath)) | Out-Null; if($Screen){$graphics.CopyFromScreen($window.Left,$window.Top,0,0,$bitmap.Size)}; $bitmap.Save($targetPath,[Drawing.Imaging.ImageFormat]::Png)
}finally{$graphics.Dispose();$bitmap.Dispose()}
$window
