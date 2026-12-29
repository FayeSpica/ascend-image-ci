import ast, importlib.metadata as m
from pathlib import Path
for p,v in {'mindiesd':'3.4.1','ascend-catlass-dsl':'2.2.0','torch':'2.13.0+cpu','transformers':'5.19.0','diffusers':'0.42.1','vllm':'0.35.0+empty','vllm-omni':'0.35.0+ga0826153c.npu'}.items():
    assert m.version(p)==v,p
    print(p,v)
root=m.distribution('mindiesd').locate_file('mindiesd')
assert 'aie_ascendc' in (root/'env.py').read_text()
assert (root/'ops/vendors/aie_ascendc').is_dir()
tree=ast.parse((root/'layers/flash_attn/sparse_flash_attn.py').read_text())
fn=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='sparse_attention')
assert {'num_key_value_heads','return_lse','sparse_type','video_spans','precision','inner_precise'} <= {a.arg for a in fn.args.args+fn.args.kwonlyargs}
assert 'if not is_a5(' in Path('/opt/candidate/vllm_omni/diffusion/models/magi2/layers/npu/turbo_vae_norm.py').read_text()

from packaging.requirements import Requirement
deps = [Requirement(r) for r in m.requires('vllm-omni')]
assert any(r.name == 'mindiesd' and str(r.specifier) == '==3.4.1' for r in deps)

for line in Path('/tmp/base.constraints').read_text().splitlines():
    package, expected = line.split('==')
    assert m.version(package) == expected, line
    print(package, expected)
assert m.version('torch-npu').split('+')[0] == '2.13.0.post1'
