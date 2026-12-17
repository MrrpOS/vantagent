from infer_rvc_python import BaseLoader

converter = BaseLoader(only_cpu=False, hubert_path=None, rmvpe_path=None)
applied_conf = False


def convert_audio(tag: str, file_model: str, file_index: str = ""):
    global applied_conf

    if not applied_conf:
        converter.apply_conf(
            tag=tag,
            file_model=file_model,
            pitch_algo="rmvpe+",
            pitch_lvl=0,
            file_index=file_index,
            index_influence=1.0,
            respiration_median_filtering=3,
            envelope_ratio=0.25,
            consonant_breath_protection=0.33,
        )
        applied_conf = True

    result = converter("audio/out.wav", tag, False)
    print(result)
