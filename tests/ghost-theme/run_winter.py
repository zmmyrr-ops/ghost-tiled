"""Exercise winter, legacy autumn collections and rectangular backgrounds in Tiled."""
import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('--tiled', required=True)
parser.add_argument('--config-root', type=Path, required=True)
parser.add_argument('--output', type=Path)
args = parser.parse_args()
root = args.config_root.resolve()
plugin = Path(__file__).resolve().parents[2] / 'src/tiled/extensions/ghost-theme/ghost-theme.js'
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp).resolve()
    maps = project / 'Map_model'
    maps.mkdir()
    for season in ('winter-formal', 'abandoned-formal'):
        folder = Path('Map_img/themes') / season
        shutil.copytree(root / folder, project / folder)
    shutil.copy2(root / 'Map_img/map01.png', project / 'Map_img')
    for number in (1, 16, 29):
        src = root / 'Map_model' / f'Map_{number}.tmx'
        doc = ET.parse(src)
        for image in doc.iter('image'):
            if not (maps / image.get('source')).exists():
                image.set('source', str((src.parent / image.get('source')).resolve()))
        doc.write(maps / src.name, encoding='utf-8')
    wide = ET.parse(maps / 'Map_1.tmx')
    wide.getroot().set('width','60')
    wide.getroot().set('height','30')
    wide.write(maps / 'wide.tmx', encoding='utf-8')
    script = project / 'winter.js'
    script.write_text('var GhostThemeHeadless=true;var __filename=' + json.dumps(str(plugin))
                      + ';\n' + plugin.read_text() + '\nvar dir=' + json.dumps(str(maps)) + ';\n' + """
function check(ok,msg){if(!ok)throw new Error(msg);}
GhostTheme.setResourceRoot(FileInfo.path(dir));
var format=tiled.mapFormat('tmx');
[1,16,29].forEach(function(n){
    var map=format.read(dir+'/Map_'+n+'.tmx');
    function layer(name){return map.layers.filter(function(g){return g.name===name;})[0];}
    function road(){
        var r=layer('Road'),bits='';
        for(var y=0;y<map.height;y++)for(var x=0;x<map.width;x++)bits+=r.tileAt(x,y)?'1':'0';
        return bits;
    }
    var before=road(),props=layer('GhostTheme_Props'),count=props?props.objectCount:0;
    var result=GhostTheme.generateEnvironment(map,{theme:'winter'});
    tiled.log(n+' winter '+JSON.stringify(result));
    check(result.hay&&result.leaves&&result.scatter&&(result.grass||result.skipped.indexOf('Grass')>=0),'missing auto decoration '+n);
    check(road()===before,'road changed');
    check(layer('GhostTheme_Props').objectCount===count,'device count');
    check(GhostTheme.propCatalog(map).length===7,'wrong catalog');
    check(!layer('GhostTheme_Corners')&&layer('GhostTheme_Base').objectCount===9,'background');
    GhostTheme.place(map,21,600,840,.8,true);
    var path=dir+'/winter'+n+'.tmx';
    format.write(map,path);
    map=format.read(path);
    check(map.property('ghost.mapTheme')==='winter'&&road()===before,'reopen');
    GhostTheme.generateEnvironment(map,{});
    check(map.property('ghost.mapTheme')==='winter','default theme changed');
    GhostTheme.applyTheme(map,'autumn');
    if(n===1){
        GhostTheme.generateEnvironment(map,{theme:'autumn'});
        format.write(map,dir+'/autumn.tmx');
    }
    props=layer('GhostTheme_Props');
    var prop=props.objects[props.objectCount-1];
    check(prop.tile.tileset.name==='abandoned-decorations-formal'&&prop.x===600&&prop.y===840&&prop.tileFlippedHorizontally,'manual device transfer');
    check(!layer('GhostTheme_Edges').objects.some(function(o){return o.tile.tileset.name==='winter-decorations-formal';}),'snow remains');
    GhostTheme.applyOriginalTheme(map);
    check(!layer('GhostTheme_Base').visible&&!props.visible&&before===road(),'original');
    GhostTheme.generateEnvironment(map,{theme:'winter'});
    check(props.objectCount===count+1&&before===road(),'device or road lost');
    if(n===1){
        map=format.read(dir+'/wide.tmx');
        GhostTheme.applyTheme(map,'winter');
        var area=0;
        layer('GhostTheme_Base').objects.forEach(function(o){area+=o.width*o.height;});
        check(Math.abs(area-6000*3000)<1,'crop');
    }
});
tiled.log('WINTER_OK');
""")
    result = subprocess.run([args.tiled, '--new-instance', '--evaluate', str(script)],
                            env=dict(os.environ, QT_QPA_PLATFORM='offscreen'),
                            text=True, capture_output=True, timeout=120)
    print(result.stdout.strip())
    if result.returncode or 'WINTER_OK' not in result.stdout:
        raise AssertionError(result.stderr)
    assert not (maps / 'ghost-theme-assets-v1').exists()
    for path in maps.glob('winter*.tmx'):
        doc = ET.parse(path)
        for img in doc.iter('image'):
            name = img.get('source')
            if 'themes/' in name:
                assert name.startswith('../Map_img/themes/winter-formal/'), name
                assert (maps / name).is_file(), name
    if args.output:
        shutil.copytree(project, args.output, dirs_exist_ok=True)
