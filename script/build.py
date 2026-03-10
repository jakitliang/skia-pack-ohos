#! /usr/bin/env python3

import common, os, subprocess, sys

def main():
  os.chdir(os.path.join(os.path.dirname(__file__), os.pardir, 'skia'))

  build_type = common.build_type()
  machine = common.machine()
  host = common.host()
  host_machine = common.host_machine()
  target = common.target()
  ndk = common.ndk()
  is_component = common.component_build()

  tools_dir = "depot_tools"
  ninja = 'ninja.bat' if 'windows' == host else 'ninja'
  isIos = 'ios' == target or 'iosSim' == target
  isTvos = 'tvos' == target or 'tvosSim' == target
  isIosSim = 'iosSim' == target
  isTvosSim = 'tvosSim' == target
  isOhos = 'ohos' == target
  isLinux = 'linux' == target or 'ohos' == target
  # region Tencent Code
  # isMacos = 'macos' == target
  # endregion

  target = 'linux' if target == 'ohos' else target

  if build_type == 'Debug':
    args = ['is_debug=true']
  else:
    args = ['is_official_build=true']

  args += [
    'target_cpu="' + machine + '"',
    'is_component_build=' + ('true' if is_component else 'false'),  # 默认静态库，加 --component-build 为动态库
    # region Tencent Code
    'skia_use_dng_sdk=false',
    # endregion
    'skia_use_system_expat=false',
    'skia_use_system_libjpeg_turbo=false',
    'skia_use_system_libpng=false',
    'skia_use_system_libwebp=false',
    # region Tencent Code
    # 'skia_use_system_zlib=false',
    'skia_use_system_zlib=true',
    # endregion
    'skia_use_sfntly=false',
    'skia_use_system_freetype2=false',
    'skia_use_system_harfbuzz=false',
    'skia_pdf_subset_harfbuzz=true',
    'skia_use_system_icu=false',
    'skia_enable_skottie=true'
  ]

  # region Tencent Code
  #if isMacos or isIos or isTvos:
  #    if isMacos:
  #        args += ['skia_use_fonthost_mac=true']
  if 'macos' == target or isIos or isTvos:
  # endregion
    args += ['extra_cflags_cc=["-frtti"]']
    args += ['skia_use_metal=true']
    if isIos:
      args += ['target_os="ios"']
      if isIosSim:
        args += ['ios_use_simulator=true']
        # region Tencent Code
        # args += ['extra_cflags=["-mios-simulator-version-min=12.0"]']
        # endregion
      else:
        args += ['ios_min_target="12.0"']
    else:
      if isTvos:
        args += ['target_os="tvos"']
        # Metal needs tvOS version 14 and SK_BUILD_FOR_TVOS to skip legacy iOS checks
        if isTvosSim:
          args += ['ios_use_simulator=true']
          args += ['extra_cflags=["-mtvos-simulator-version-min=14", "-DSK_BUILD_FOR_TVOS"]']
        else:
          args += ['extra_cflags=["-mtvos-version-min=14", "-DSK_BUILD_FOR_TVOS"]'] 
      else:
        if 'arm64' == machine:
          args += ['extra_cflags=["-stdlib=libc++"]']
        else:
          args += ['extra_cflags=["-stdlib=libc++", "-mmacosx-version-min=10.13"]']
  elif 'linux' == target:
    if isOhos:
      if 'arm64' == machine:
        # TODO: use clang on all targets!
        args += [
          # region Tencent Code
          'skia_enable_fontmgr_ohos=true',
          #'skia_use_system_zlib=false',  # OHOS 下自编 zlib，out 中产出 libzlib.a
          #'skia_use_dng_sdk=true',  # DNG/RAW 解码，需配合 skia_use_piex（Linux 默认 true）
          'skia_use_egl=true',
          'skia_use_angle=true',
          'skia_gl_standard="gles"',
          'skia_use_libwebp_decode=true',
          #'skia_use_libwebp_encode=true',
          #'skia_use_no_webp_encode=false',
          'skia_use_libjpeg_turbo_decode=true',
          #'skia_use_libjpeg_turbo_encode=true',
          # endregion
          'extra_cflags_cc=["-fno-exceptions", "-fno-rtti", "-flax-vector-conversions=all", "-D_GLIBCXX_USE_CXX11_ABI=0"]',
          'cc="clang"',
          'cxx="clang++"',
          # region Tencent Code
          # is_component_build 已在上方统一设为 false（静态库）
          'is_ohos=true',
          # endregion
        ]
        # args += ['extra_ldflags=["-lc++"]']
      else:
        args += [
          # region Tencent Code
          'skia_enable_fontmgr_ohos=true',
          #'skia_use_system_zlib=false',  # OHOS 下自编 zlib，out 中产出 libzlib.a
          #'skia_use_dng_sdk=true',  # DNG/RAW 解码，需配合 skia_use_piex（Linux 默认 true）
          'skia_use_egl=true',
          'skia_use_angle=true',
          'skia_gl_standard="gles"',
          'skia_use_libwebp_decode=true',
          #'skia_use_libwebp_encode=true',
          #'skia_use_no_webp_encode=false',
          'skia_use_libjpeg_turbo_decode=true',
          #'skia_use_libjpeg_turbo_encode=true',
          # endregion
          'extra_cflags_cc=["-fno-exceptions", "-fno-rtti", "-flax-vector-conversions=all", "-D_GLIBCXX_USE_CXX11_ABI=0"]',
          'cc="clang"',
          'cxx="clang++"',
          # region Tencent Code
          # is_component_build 已在上方统一设为 false（静态库）
          'is_ohos=true',
          # endregion
        ]
    else:
      if 'arm64' == machine:
        # TODO: use clang on all targets!
        args += [
            'skia_gl_standard="gles"',
            'extra_cflags_cc=["-fno-exceptions", "-fno-rtti", "-flax-vector-conversions=all", "-D_GLIBCXX_USE_CXX11_ABI=0"]',
            'cc="clang"',
            'cxx="clang++"',
        ]
      else:
        args += [
            'extra_cflags_cc=["-fno-exceptions", "-fno-rtti","-D_GLIBCXX_USE_CXX11_ABI=0"]',
            'cc="gcc-9"',
            'cxx="g++-9"',
        ]
  elif 'windows' == target:
    args += [
      'skia_use_direct3d=true',
      'extra_cflags=["-DSK_FONT_HOST_USE_SYSTEM_SETTINGS"]',
    ]
    # region Tencent Code
    #if 'windows' == host:
    #    clang_path = shutil.which('clang-cl.exe')
    #    if not clang_path:
    #        raise Exception("Please install LLVM from https://releases.llvm.org/, and make sure that clang-cl.exe is available in PATH")
    #    args += [
    #        'clang_win="' + os.path.dirname(os.path.dirname(clang_path)) + '"',
    #        'is_trivial_abi=false',
    #        ]
    # endregion
  elif 'android' == target:
    args += [
      'ndk="'+ ndk + '"'
    ]
  elif 'wasm' == target:
    # brew install emscripten binaryen llvm nodejs
    # echo "BINARYEN_ROOT = '/usr/local'" >> ~/.emscripten
    # echo "LLVM_ROOT = '/opt/homebrew/opt/llvm/bin'" >> ~/.emscripten
    # echo "NODE_JS = '/opt/homebrew/bin/node'" >> ~/.emscripten

    # see skia/modules/canvaskit/compile.sh for reference:
    args += [
        'skia_use_dng_sdk=false',
        'skia_use_libjpeg_turbo_decode=true',
        'skia_use_libjpeg_turbo_encode=true',
        'skia_use_libpng_decode=true',
        'skia_use_libpng_encode=true',
        'skia_use_libwebp_decode=true',
        'skia_use_libwebp_encode=true',
        'skia_use_wuffs=true',
        'skia_use_lua=false',
        'skia_use_webgl=true',
        # region Tencent Code
        'skia_enable_fontmgr_ohos=true',
        # endregion
        'skia_use_piex=false',
        'skia_use_system_libpng=false',
        'skia_use_system_freetype2=false',
        'skia_use_system_libjpeg_turbo=false',
        'skia_use_system_libwebp=false',
        'skia_enable_tools=false',
        'skia_enable_fontmgr_custom_directory=false',
        'skia_enable_fontmgr_custom_embedded=true',
        # region Tencent Code
        # 'skia_enable_fontmgr_custom_empty=true',
        'skia_enable_fontmgr_custom_empty=false',
        # endregion
        'skia_use_webgl=true',
        'skia_gl_standard="webgl"',
        'skia_use_gl=true',
        'skia_enable_gpu=true',
        'skia_enable_svg=true', # other targets have this set in skia.gni
        'skia_use_expat=true',   # other targets have this set in skia.gni
        # region Tencent Code
        # 'extra_cflags=["-DSK_SUPPORT_GPU=1", "-DSK_GL", "-DSK_DISABLE_LEGACY_SHADERCONTEXT", "-sSUPPORT_LONGJMP=wasm"]'
        'extra_cflags=["-DSK_SUPPORT_GPU=1", "-DSK_GL", "-DSK_DISABLE_LEGACY_SHADERCONTEXT"]'
        # endregion
    ]

  if 'linux' == host and 'arm64' == host_machine:
    tools_dir = 'tools'
    ninja = 'ninja-linux-arm64'
  args += [
      'skia_enable_skparagraph=true',
      'skia_enable_skshaper=true',
      'skia_enable_skunicode=true',
      'skia_use_harfbuzz=true',
  ]
  print(f'mytag args ---> \n {args}')

  out = os.path.join('out', build_type + '-' + target + '-' + machine)
  gn = 'gn.exe' if 'windows' == host else 'gn'
  print([os.path.join('bin', gn), 'gen', out, '--args=' + ' '.join(args)])
  subprocess.check_call([os.path.join('bin', gn), 'gen', out, '--args=' + ' '.join(args)])
  # region Tencent Code
  #subprocess.check_call([os.path.join('..', tools_dir, ninja), '-C', out, 'skia', 'modules'])

  subprocess.check_call([os.path.join('..', tools_dir, ninja), '-C', out, 'skia', 'modules', '-v', '-dkeeprsp'])
  # endregion

  return 0

if __name__ == '__main__':
  sys.exit(main())
