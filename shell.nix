{
  pkgs ? import <nixpkgs> { },
}:
pkgs.mkShell {
  name = "python-dev-env";

  buildInputs = with pkgs; [
    jdk8
    eclipses.eclipse-java

    (python313.withPackages(ps: with ps; [
      # multiprocess
      networkx
      matplotlib
      scipy
      libpysal
    ]))

    # VSCode
    (vscode-with-extensions.override {
      # When the extension is already available in the default extensions set.
      vscodeExtensions = with vscode-extensions; [
        jnoortheen.nix-ide
        ms-python.python
        # ms-python.vscode-pylance
        ms-python.black-formatter
      ];
    })
  ];

  shellHook = ''
    echo "CRC dev environment ready!

    Python:
    $(python --version)
    "
  '';
}
