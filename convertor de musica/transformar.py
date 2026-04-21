import streamlit as st
import yt_dlp
import os
import io

# Configuração da página
st.set_page_config(page_title="Music Downloader", page_icon="🎵")

st.title("🎵 Conversor de Link para Áudio")
st.markdown("Transforme links de vídeos em arquivos MP3 de alta qualidade.")

url = st.text_input("Cole o link da música aqui (YouTube, etc):")

if st.button("Converter e Preparar Download"):
    if url:
        with st.spinner("Processando áudio... isso pode levar alguns segundos."):
            try:
                # 1. Configurações para extrair o áudio
                # O arquivo temporário será salvo como 'temp_audio.mp3'
                ydl_opts = {
                    'format': 'bestaudio/best',
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                    'outtmpl': 'temp_audio.%(ext)s',
                }

                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    # Extrai informações para pegar o título real da música
                    info = ydl.extract_info(url, download=True)
                    titulo_musica = info.get('title', 'minha_musica')
                    arquivo_final = "temp_audio.mp3"

                # 2. Ler o arquivo para a memória (Buffer)
                with open(arquivo_final, "rb") as f:
                    musica_bytes = io.BytesIO(f.read())

                # 3. Exibir Player e Botão de Download
                st.success(f"Pronto: {titulo_musica}")
                st.audio(musica_bytes, format="audio/mp3")
                
                st.download_button(
                    label="📥 Baixar MP3",
                    data=musica_bytes,
                    file_name=f"{titulo_musica}.mp3",
                    mime="audio/mp3"
                )

                # 4. Limpar o arquivo temporário do servidor
                if os.path.exists(arquivo_final):
                    os.remove(arquivo_final)

            except Exception as e:
                st.error(f"Ocorreu um erro: {e}")
    else:
        st.warning("Por favor, insira um link válido antes de clicar.")

st.info("Nota: Certifique-se de que o FFmpeg esteja instalado no sistema.")