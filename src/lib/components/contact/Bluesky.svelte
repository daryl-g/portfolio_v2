<div class="doomscrolling-the-app">
	<div class="fancy-image-that-shows-ones-personality"></div>
	<div class="image-that-shows-what-one-looks-like">
		<img
			src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/bafkreidyzjmxmrtt2gpnqa7nqb6z2t7xruifzt4ftdiwrcxmnzavdzigvu.webp"
			alt="Max-Verstappen-answering-a-question"
		/>
	</div>
	<div class="many-things-below-the-fancy-image">
		<div class="pressing-thingies">
			<div class="here-just-for-fun">
				<button type="button">
					<span class="material-symbols-outlined">chat</span>
					<p>DM me!</p>
				</button>
			</div>
			<div class="why-tho">
				<a
					href="https://bsky.app/profile/daryldao.com"
					target="_blank"
					rel="noopener noreferrer"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<button type="button">
						<span class="material-symbols-outlined">add</span>
						<p>Follow</p>
					</button>
				</a>
			</div>
		</div>
		<div class="mein-name">
			<h1>Daryl</h1>
			<p>@daryldao.com</p>
		</div>
		<div class="dich-aber-lange">
			<p>
				Handling and building daytah stuff by day, handling and building more football dahtah stuff,
				and occasionally I play games, by night.
			</p>
		</div>
	</div>
</div>

<style>
	.doomscrolling-the-app {
		grid-area: bluesky;
		position: relative;
		width: 100%;
		height: fit-content;
		background-color: #151d28;
		border-radius: inherit;
		font-family: 'Inter', system-ui, sans-serif;
	}

	.fancy-image-that-shows-ones-personality {
		width: 100%;
		aspect-ratio: 4 / 1;
		background-image: url('https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/lfndtoirttvx.jpg');
		background-size: cover;
		background-position: center;
		border-top-left-radius: 20px;
		border-top-right-radius: 20px;
	}

	.image-that-shows-what-one-looks-like {
		position: absolute;
		top: 35%;
		left: 1rem;
		z-index: 1;
		width: 95px;
		aspect-ratio: 1 / 1;
		transform: translateY(-50%);
		overflow: hidden;
		border: 4px solid #151d28;
		border-radius: 50%;
	}

	@media (max-width: 420px) {
		.fancy-image-that-shows-ones-personality {
			aspect-ratio: 3 / 1;
		}

		.image-that-shows-what-one-looks-like {
			width: 80px;
		}
	}
	@media (min-width: 421px) and (max-width: 1023px) {
		.fancy-image-that-shows-ones-personality {
			aspect-ratio: 8 / 1;
		}

		.image-that-shows-what-one-looks-like {
			width: 80px;
		}
	}
	@media (min-width: 1024px) and (max-width: 1280px) {
		.fancy-image-that-shows-ones-personality {
			aspect-ratio: 4 / 1;
		}

		.image-that-shows-what-one-looks-like {
			top: 25%;
			width: 70px;
		}
	}

	.image-that-shows-what-one-looks-like img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
	}

	.many-things-below-the-fancy-image {
		padding-bottom: 1rem;
	}

	.pressing-thingies {
		display: flex;
		flex-direction: row;
		gap: 0.8rem;
		justify-content: flex-end;
		margin: 0.7rem 1.2rem 0 0;
	}

	.why-tho button,
	.here-just-for-fun button {
		display: flex;
		flex-direction: row;
		background-color: #0f73ff;
		color: #fff;
		font-size: clamp(0.7rem, 1dvw, 0.9rem);
		font-weight: 500;
		border-radius: 20px;
		padding: 0.3rem 0.7rem;
		cursor: pointer;
	}

	.why-tho button {
		font-weight: 500;
		cursor: pointer;
	}

	.here-just-for-fun button {
		background-color: #212e3e;
	}

	.why-tho span,
	.here-just-for-fun span {
		font-size: clamp(1.2rem, 1dvw, 1.3rem);
		color: #fff;
	}

	.why-tho span {
		margin-right: 0.1rem;
	}

	.here-just-for-fun span {
		margin-right: 0.4rem;
	}

	.mein-name {
		margin: clamp(0.1rem, 1dvw, 0.5rem) 0 0 1.2rem;
	}

	.mein-name h1 {
		color: #fff;
		font-size: clamp(1.4rem, 1dvw, 1.5rem);
		font-weight: 700;
	}

	.mein-name p {
		color: #abb8c9;
		font-size: clamp(0.9rem, 1dvw, 1rem);
	}

	.dich-aber-lange {
		margin: clamp(0.7rem, 1dvw, 1rem) 1.2rem 0 1.2rem;
		color: #fff;
		font-size: clamp(0.8rem, 1dvw, 0.9rem);
	}
</style>
