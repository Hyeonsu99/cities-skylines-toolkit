using System.IO;
using Colossal.Logging;
using Colossal.UI;
using Game;
using Game.Modding;
using Game.SceneFlow;

namespace SintanjinMapBuilder
{
    public class Mod : IMod
    {
        public static readonly ILog Log = LogManager.GetLogger(nameof(SintanjinMapBuilder)).SetShowsErrorsInUI(false);
        public const string IconHost = "sintanjin";

        public void OnLoad(UpdateSystem updateSystem)
        {
            Log.Info("[SintanjinMapBuilder] Loaded! Hotkeys: F6=ALL(Resources+Trees+Roads), Ctrl+Shift+H=BackboneRoads, Ctrl+Shift+K=ClearRoads, Ctrl+Shift+R=Resources, Ctrl+Shift+T=Trees, Ctrl+Shift+X=ClearWildTrees.");
            updateSystem.UpdateBefore<SintanjinMapBuilderSystem, Game.Tools.GenerateNodesSystem>(SystemUpdatePhase.Modification1);

            // 모드 폴더의 Icons/ 를 coui://sintanjin/ 으로 노출 (KR_LowResidential.Prefab 의 m_Icon 이 참조)
            if (GameManager.instance.modManager.TryGetExecutableAsset(this, out var asset))
            {
                string icons = Path.Combine(Path.GetDirectoryName(asset.path), "Icons");
                UIManager.defaultUISystem.AddHostLocation(IconHost, icons, false);
                Log.Info($"[SintanjinMapBuilder] coui://{IconHost}/ -> {icons}");
            }
            else
            {
                Log.Warn("[SintanjinMapBuilder] executable asset not found; coui://" + IconHost + "/ not registered.");
            }
        }

        public void OnDispose()
        {
            UIManager.defaultUISystem?.RemoveHostLocation(IconHost);
            Log.Info("[SintanjinMapBuilder] Disposed.");
        }
    }
}
