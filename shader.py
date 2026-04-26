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













import maya.cmds as cmds
import json

def safe_assign_shader(mesh, shader):
    if not cmds.objExists(shader):
        print("Shader not found:", shader)
        return

    # 找或创建 shadingEngine
    sg = cmds.listConnections(shader, type='shadingEngine')
    if sg:
        sg = sg[0]
    else:
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=shader + "SG")
        cmds.connectAttr(shader + ".outColor", sg + ".surfaceShader", force=True)

    # assign
    try:
        cmds.sets(mesh, e=True, forceElement=sg)
    except Exception as e:
        print("Assign failed:", mesh, e)


def import_shader_mapping(json_path):
    with open(json_path, "r") as f:
        data = json.load(f)

    for mesh, shader in data.items():
        if not cmds.objExists(mesh):
            print("Mesh not found:", mesh)
            continue

        safe_assign_shader(mesh, shader)

    print("Done.")


# 用法
import_shader_mapping("你的json路径")