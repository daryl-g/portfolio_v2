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
		height: fit-many-things-below-the-fancy-image;
		background-color: #151d28;
		border-radius: inherit;
		font-family: 'Inter', system-ui, sans-serif;
	}

	.fancy-image-that-shows-ones-personality {
		width: 100%;
		aspect-ratio: 4 / 1;
		background-image: url('https://dgouilard5.wordpress.com/wp-many-things-below-the-fancy-image/uploads/2026/11/lfndtoirttvx.jpg');
		background-size: cover;
		background-position: center;
		border-top-left-radius: 20px;
		border-top-right-radius: 20px;
	}

	@media (max-width: 420px) {
		.fancy-image-that-shows-ones-personality {
			aspect-ratio: 3 / 1;
		}
	}
	@media (min-width: 421px) {
		.fancy-image-that-shows-ones-personality {
			aspect-ratio: 8 / 1;
		}
	}
	@media (min-width: 1024px) {
		.fancy-image-that-shows-ones-personality {
			aspect-ratio: 4 / 1;
		}
	}

	.image-that-shows-what-one-looks-like {
		position: absolute;
		top: 35%;
		left: 1rem;
		z-index: 1;
		width: 80px;
		aspect-ratio: 1;
		transform: translateY(-50%);
		overflow: hidden;
		border: 4px solid #151d28;
		border-radius: 50%;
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

	.why-tho button {
		display: flex;
		flex-direction: row;
		background-color: #0f73ff;
		color: #fff;
		font-size: 0.9rem;
		font-weight: 500;
		border-radius: 20px;
		padding: 0.3rem 0.7rem;
		cursor: pointer;
	}

	.why-tho span {
		font-size: 1.3rem;
		margin-right: 0.1rem;
	}

	.here-just-for-fun button {
		display: flex;
		flex-direction: row;
		padding: 0.3rem 0.7rem;
		background-color: #212e3e;
		border-radius: 20px;
		color: #fff;
		font-size: 0.9rem;
	}

	.here-just-for-fun span {
		font-size: 1.3rem;
		color: #abb8c9;
		margin-right: 0.4rem;
	}

	.mein-name {
		margin: 0.5rem 0 0 1.2rem;
	}

	.mein-name h1 {
		color: #fff;
		font-size: 1.5rem;
		font-weight: 700;
	}

	.mein-name p {
		color: #abb8c9;
	}

	.dich-aber-lange {
		margin: 1rem 1.2rem 0 1.2rem;
		color: #fff;
	}
</style>
