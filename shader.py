import maya.cmds as cmds
import json
import os

def export_shader_mapping(root, output_path):
    if not cmds.objExists(root):
        raise Exception("Root does not exist")

    # 找所有 mesh shape
    meshes = cmds.listRelatives(root, allDescendents=True, type='mesh', fullPath=True) or []

    result = {}

    for mesh in meshes:
        # 找 shadingEngine
        sgs = cmds.listConnections(mesh, type='shadingEngine') or []
        if not sgs:
            continue

        sg = sgs[0]

        # 找 shader（surfaceShader）
        shaders = cmds.ls(cmds.listConnections(sg + ".surfaceShader"), materials=True)
        if not shaders:
            continue

        shader = shaders[0]

        result[mesh] = shader

    # 写 JSON
    with open(output_path, "w") as f:
        json.dump(result, f, indent=4)

    print("Exported to:", output_path)


# 用法
selected = cmds.ls(selection=True)
if not selected:
    raise Exception("Please select a root group")

root = selected[0]
output_path = os.path.join(cmds.workspace(q=True, rd=True), "shader_mapping.json")

export_shader_mapping(root, output_path)